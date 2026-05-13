from pageobjects.Dashboard import Dashboard


class Login:

    def __init__(self, page):
        self.page = page
        self.username = page.get_by_placeholder("email@example.com")
        self.password = page.get_by_placeholder("enter your passsword")
        self.login_button = page.get_by_role("button", name="login")


    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        dashboardpage = Dashboard(self.page)
        return dashboardpage
