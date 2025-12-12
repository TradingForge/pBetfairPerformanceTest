from betfair import Betfair

# Replace with your Betfair API credentials
app_key = 'your_app_key'
username = 'your_username'
password = 'your_password'

# Create a Betfair object
betfair = Betfair(app_key=app_key, username=username, password=password)

# Specify the market you're interested in
market_id = 'your_market_id'

# Get market information
market_catalogue = betfair.betting.list_market_catalogue(
    filter={'marketIds': [market_id]},
    max_results=1
)

# Check if the market is found
if market_catalogue:
    market = market_catalogue[0]

    # Iterate through runners to find selectionId
    for runner in market['runners']:
        selection_id = runner['selectionId']
        print(f"Selection ID: {selection_id}")
else:
    print("Market not found.")

if market_catalogue:
    market = market_catalogue[0]

    # Iterate through runners to find selectionId
    for runner in market['runners']:
        selection_id = runner['selectionId']
        print(f"Selection ID: {selection_id}")
else:
    print("Market not found.")
