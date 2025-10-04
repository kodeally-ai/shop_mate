import requests
import os
from dotenv import load_dotenv
from typing import Optional, Dict, Any

load_dotenv()

def search_ebay_products(
    query: str,
    max_results: int = 5,
    filters: Optional[Dict[str, Any]] = None
):
    """
    Search eBay for products using the Finding API.

    Args:
        query (str): 
            Search query string for products (e.g., "phone case").
        
        max_results (int, optional): 
            Number of results to return (default 5).
        
        filters (dict, optional): 
            Dictionary of eBay item filters. Each key should match an eBay 
            Finding API `itemFilter` name. Example:
            
            filters={
                "MinPrice": "20",
                "MaxPrice": "100",
                "Condition": "New",
                "FreeShippingOnly": "true",
                "TopRatedSellerOnly": "true"
            }

            Common supported filters include:
                - **MinPrice / MaxPrice** (str): Price range in USD (or marketplace currency).
                - **Condition** (str): Product condition. Typical values: 
                    "New", "Used", "ManufacturerRefurbished".
                - **FreeShippingOnly** (str/bool): "true" or "false".
                - **TopRatedSellerOnly** (str/bool): Restrict to top-rated sellers.
                - **LocatedIn** (str): Country code (e.g., "US", "UK").
                - **ListingType** (str): "Auction", "FixedPrice", "StoreInventory".
                - **Seller** (str): Specific seller username.
                - **FeedbackScoreMin** (str/int): Minimum seller feedback score.
                - **MaxHandlingTime** (str/int): Maximum number of handling days.


    Returns:
        List[dict]: List of product dictionaries with details, e.g.
            {
                'item_id': '12345',
                'title': 'Product Title',
                'price': 59.99,
                'currency': 'USD',
                'condition': 'New',
                'url': 'https://www.ebay.com/itm/...',
                'location': 'USA',
                'shipping_cost': 0.0,
                'seller_username': 'best_seller',
                'seller_score': 1500,
                'seller_rating_pct': 99.8,
                'top_rated': True,
                'image_url': 'https://...',
            }
    """

    print("="*100)
    print("search_ebay_products",query)
    print("max_results",max_results)
    print("filters",filters)
    print("="*100)
    app_id = os.getenv('EBAY_APP_ID')
    if not app_id:
        raise ValueError("EBAY_APP_ID not found in environment variables")
    
    env = os.getenv('EBAY_ENV', 'PRODUCTION').upper()
    if env not in ['PRODUCTION', 'SANDBOX']:
        raise ValueError(f"Invalid EBAY_ENV value: '{env}'. Must be 'PRODUCTION' or 'SANDBOX'")
    
    base = 'svcs.ebay.com' if env == 'PRODUCTION' else 'svcs.sandbox.ebay.com'
    
    params = {
        'OPERATION-NAME': 'findItemsAdvanced',
        'SERVICE-VERSION': '1.0.0',
        'SECURITY-APPNAME': app_id,
        'RESPONSE-DATA-FORMAT': 'JSON',
        'keywords': query,
        'paginationInput.entriesPerPage': max_results,
        'sortOrder': 'BestMatch',
        'outputSelector(0)': 'SellerInfo',
    }

    # Default filters
    default_filters = [
        {"name": "FeedbackScoreMin", "value": "10"},
        {"name": "ListingType", "value": "FixedPrice"}
    ]

    # Add custom filters if provided
    if filters:
        for k, v in filters.items():
            default_filters.append({"name": k, "value": v})

    # Inject into params dynamically
    for i, f in enumerate(default_filters):
        params[f"itemFilter({i}).name"] = f["name"]
        params[f"itemFilter({i}).value"] = f["value"]

    url = f'https://{base}/services/search/FindingService/v1'
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    ack = data['findItemsAdvancedResponse'][0]['ack'][0]
    if ack == 'Failure':
        error_msg = data['findItemsAdvancedResponse'][0].get('errorMessage', [{}])[0]
        raise Exception(f"eBay API Error: {error_msg}")
    
    items = data['findItemsAdvancedResponse'][0]['searchResult'][0].get('item', [])
    if not items:
        return []

    products = []
    for item in items:
        seller_info = item.get('sellerInfo', [{}])[0]
        selling_status = item.get('sellingStatus', [{}])[0]
        shipping_info = item.get('shippingInfo', [{}])[0]
        
        feedback_score = int(seller_info.get('feedbackScore', ['0'])[0])
        feedback_pct = float(seller_info.get('positiveFeedbackPercent', ['0'])[0])
        
        products.append({
            'item_id': item['itemId'][0],
            'title': item['title'][0],
            'price': float(selling_status['currentPrice'][0]['__value__']),
            'currency': selling_status['currentPrice'][0]['@currencyId'],
            'condition': item.get('condition', [{}])[0].get('conditionDisplayName', ['N/A'])[0],
            'url': item['viewItemURL'][0],
            'location': item.get('location', ['N/A'])[0],
            'shipping_cost': float(shipping_info.get('shippingServiceCost', [{'__value__': '0'}])[0]['__value__']),
            'seller_username': seller_info['sellerUserName'][0],
            'seller_score': feedback_score,
            'seller_rating_pct': feedback_pct,
            'top_rated': seller_info.get('topRatedSeller', ['false'])[0] == 'true',
            'image_url': item.get('galleryURL', [''])[0],
        })

    return products
