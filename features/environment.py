import os
import csv
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import datetime

def before_all(context):
    context.report_data = []

def before_scenario(context,scenario):
    context.captured_message = "No message captured"

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-backgounding-occluded-windows")

    driver_path = ChromeDriverManager().install()
    if "THIRD_PARTY_NOTICES" in driver_path:
        driver_path=os.path.join(os.path.dirname(driver_path), "chromedriver")

    context.driver = webdriver.Chrome(service=Service(executable_path=driver_path), options=options)
    context.driver.implicitly_wait(10)

def after_step(context, step):
    time.sleep(2)


def after_scenario(context, scenario):
    context.report_data.append({
        "Scenario": scenario.name,
        "Status": scenario.status.name.upper(),
        "Browser Message": getattr(context, 'captured_message', "N/A")
    })
    if hasattr(context, 'driver'):
        context.driver.quit()

def after_all(context):
    
    filename = "acme_test_report.csv"
    timestamp = datetime.datetime.now().strftime("%d_%m_%y_%H_%M_%S")
    csv_filename = f"{timestamp}_{filename}"

    
    with open(csv_filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=["Scenario", "Status", "Browser Message"])
        writer.writeheader()
        writer.writerows(context.report_data)
    print(f"\n All scenarios complete. CSV Report generated: {csv_filename}")
