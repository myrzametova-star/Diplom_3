import pytest
import requests
import urllib3
from faker import Faker
from selenium import webdriver
from urls import Urls

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
fake = Faker()

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        browser = webdriver.Firefox(options=options)
        browser.set_window_size(1920, 1080)

    browser.get(Urls.BASE_URL)
    yield browser
    browser.quit()

@pytest.fixture
def created_user():
    payload = {
        "email": fake.unique.email(),
        "password": fake.password(length=10),
        "name": fake.first_name()
    }
    response = requests.post(Urls.REGISTER_API, json=payload, verify=False)
    token = response.json().get("accessToken")

    yield payload, token

    if token:
        requests.delete(Urls.USER_API, headers={"Authorization": token}, verify=False)
