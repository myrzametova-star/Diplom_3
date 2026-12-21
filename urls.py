class Urls:
    BASE_URL = "https://" + "stellarburgers." + "education-services.ru"
    FEED_URL = f"{BASE_URL}/feed"
    LOGIN_URL = f"{BASE_URL}/login"

    API_URL = f"{BASE_URL}/api"
    REGISTER_API = f"{API_URL}/auth/register"
    USER_API = f"{API_URL}/auth/user"
