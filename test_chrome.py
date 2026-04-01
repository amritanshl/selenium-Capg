from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os

print("Attempting to open Chrome...")
try:
    # This force-installs the correct driver and gets the path
    driver_path = ChromeDriverManager().install()
    
    # FIX: If the manager points to 'THIRD_PARTY_NOTICES', we redirect it to the actual binary
    if "THIRD_PARTY_NOTICES" in driver_path:
        driver_path = os.path.join(os.path.dirname(driver_path), "chromedriver")

    print(f"Using driver at: {driver_path}")
    
    service = Service(executable_path=driver_path)
    driver = webdriver.Chrome(service=service)
    
    driver.get("https://acme-test.uipath.com/login")
    print("Success! Chrome is open in the foreground.")
    
    import time
    time.sleep(5)
    driver.quit()
    
except Exception as e:
    print(f"Still failing. Error:\n{e}")