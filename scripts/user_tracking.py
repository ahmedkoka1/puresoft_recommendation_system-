import os
import time
import uuid

from datetime import datetime, timezone

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from .config import get_setting
from .api_client import send_tracking_event


# ------------------------------------------------
# Session
# ------------------------------------------------

SESSION_ID = str(uuid.uuid4())


# ------------------------------------------------
# Helpers
# ------------------------------------------------

def is_product_page(url):

    return "product-details" in url


def get_product_id(url):

    return url.rstrip("/").split("/")[-1]


def build_event(
    user_id,
    product_url,
    event,
    score,
    duration=0
):

    return {

        "session_id": SESSION_ID,

        "user_id": user_id,

        "product_id": get_product_id(product_url),

        "event": event,

        "timestamp": datetime.now(timezone.utc).isoformat(),

        "duration": duration,

        "score": score

    }


# ------------------------------------------------
# Buy Button Tracker
# ------------------------------------------------

def inject_buy_tracker(driver):

    driver.execute_script("""

        window.buyClicked = false;

        const attach = () => {

            const btn = document.querySelector("a.common_btn.buy_now");

            if(btn && !btn.dataset.tracked){

                btn.dataset.tracked = "true";

                btn.addEventListener("click",()=>{

                    window.buyClicked = true;

                });

            }

        }

        attach();

        new MutationObserver(attach).observe(

            document.body,

            {

                childList:true,

                subtree:true

            }

        );

    """)


# ------------------------------------------------
# Cart Tracke
# ------------------------------------------------

def inject_cart_tracker(driver):

    driver.execute_script("""

        window.cartClicked = false;

        const attach = ()=>{

            const btn=document.querySelector(

            "a.common_btn[wire\\\\:click\\\\.prevent='addToCart']"

            );

            if(btn && !btn.dataset.tracked){

                btn.dataset.tracked="true";

                btn.addEventListener("click",()=>{

                    window.cartClicked=true;

                });

            }

        }

        attach();

        new MutationObserver(attach).observe(

            document.body,

            {

                childList:true,

                subtree:true

            }

        );

    """)


# ------------------------------------------------
# Main
# ------------------------------------------------

def user_tracking(
    user_id="user_1",
    duration_sec=300
):

    settings = get_setting()

    options = Options()

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    options.add_experimental_option(
        "excludeSwitches",
        ["enable-automation"]
    )

    options.add_experimental_option(
        "useAutomationExtension",
        False
    )

    service = Service(
        ChromeDriverManager().install()
    )

    driver = webdriver.Chrome(
        service=service,
        options=options
    )

    wait = WebDriverWait(driver, 15)

    driver.get(settings.WEBSITE_LINK)

    on_product = False

    current_product = None

    start_time = None

    end_time = time.time() + duration_sec

    try:

        while time.time() < end_time:

            current_url = driver.current_url

            # ---------------------------
            # Enter Product
            # ---------------------------

            if is_product_page(current_url) and not on_product:

                current_product = current_url

                start_time = time.time()

                on_product = True

                inject_buy_tracker(driver)

                inject_cart_tracker(driver)

                event = build_event(

                    user_id,

                    current_product,

                    "view",

                    1

                )

                send_tracking_event(event)

            # ---------------------------
            # Exit Product
            # ---------------------------

            elif (not is_product_page(current_url)) and on_product:

                duration = round(

                    time.time() - start_time,

                    2

                )

                event = build_event(

                    user_id,

                    current_product,

                    "exit",

                    0,

                    duration

                )

                send_tracking_event(event)

                on_product = False

                current_product = None

            # ---------------------------
            # Inside Product
            # ---------------------------

            if on_product:

                buy = driver.execute_script(

                    "return window.buyClicked;"

                )

                cart = driver.execute_script(

                    "return window.cartClicked;"

                )

                if buy:

                    event = build_event(

                        user_id,

                        current_product,

                        "purchase",

                        5

                    )

                    send_tracking_event(event)

                    driver.execute_script(

                        "window.buyClicked=false;"

                    )

                if cart:

                    event = build_event(

                        user_id,

                        current_product,

                        "add_to_cart",

                        3

                    )

                    send_tracking_event(event)

                    driver.execute_script(

                        "window.cartClicked=false;"

                    )

            time.sleep(.2)

    except Exception as e:

        print(e)

    finally:

        driver.quit()

import os


USER_FILE = "last_user.txt"


def get_next_user_id():

    if not os.path.exists(USER_FILE):

        user_number = 1

    else:

        with open(USER_FILE, "r") as f:
            user_number = int(f.read()) + 1


    with open(USER_FILE, "w") as f:
        f.write(str(user_number))


    return f"user_{user_number}"
'''
if __name__ == "__main__":

    user_id = get_next_user_id()

    print(f"Starting tracking for {user_id}")

    user_tracking(
        user_id=user_id,
        duration_sec=300
    )
    '''