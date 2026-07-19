from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import pandas as pd
import urllib.parse
import datetime
import time

# Today's date
today = datetime.datetime.now().strftime("%d/%m/%Y")

print(f"Today's date: {today}")

# Read CSV
df = pd.read_csv(r"C:\Users\Shree\Desktop\AUTOMATION\whatsapp_automation\tenants.csv")

# Chrome options
options = Options()

# Use saved profile
options.add_argument(r"--user-data-dir=C:\Users\Shree\Desktop\AUTOMATION'\whatsapp_automation\chrome_profile")

driver = webdriver.Chrome(options=options)

driver.get("https://web.whatsapp.com")

time.sleep(20)

# Loop through tenants
for index, row in df.iterrows():

    print("Inside loop")

    name = row["Name"]
    phone_number = str(row["Mobile Number"])
    due_date = str(row["Rent Due Date"])
    amount = row["Amount"]


    # Check due date
    if due_date == today:

        print(f"Matched: {name}")

        # Your custom message
        message = f"Hello {name}, your PG rent of ₹{amount} is due today. Please pay on time."

        # Encode message
        encoded_message = urllib.parse.quote(message)

        # WhatsApp URL
        url = f"https://web.whatsapp.com/send?phone={phone_number}&text={encoded_message}"

        # Open chat
        driver.get(url)

        print(f"Sending message to {name}")

        # Wait for page load
        time.sleep(15)

        # Find message box
        message_box = driver.find_element(
            By.XPATH,
            '//div[@contenteditable="true"][@data-tab="10"]'
        )

        # Send message
        message_box.send_keys(Keys.ENTER)

        print(f"Message sent to {name}")

        # Delay between messages
        time.sleep(5)

print("All matching reminders completed.")