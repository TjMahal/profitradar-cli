from profitradar import reports
from profitradar.storage import load_shop

shop = load_shop()
print("Revenue:", reports.total_revenue(shop))
print("Operating profit:", reports.operating_profit(shop))
for alert in reports.get_alerts(shop):
    print(alert)