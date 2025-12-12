"""
Login tests using Page Object Model
"""
import pytest
from playwright.async_api import Page
from pages.login_page import LoginPage
from pages.home_page import HomePage


class TestLogin:
    """Test class for login functionality"""

    @pytest.fixture
    def base_url(self):
        """Base URL fixture"""
        return " https://rahulshettyacademy.com/loginpagePractise/"  # Update with your test URL

    async def test_successful_login(self, page: Page, base_url: str):
        """Test successful login"""
        # Arrange
        login_page = LoginPage(page)
        
        # Act
        await login_page.navigate(f"{base_url}/login")
        await login_page.login("testuser", "password123")
        
        # Assert
        home_page = HomePage(page)
        assert await home_page.is_user_logged_in()

    async def test_login_with_invalid_credentials(self, page: Page, base_url: str):
        """Test login with invalid credentials"""
        # Arrange
        login_page = LoginPage(page)
        
        # Act
        await login_page.navigate(f"{base_url}/login")
        await login_page.login("invaliduser", "wrongpassword")
        
        # Assert
        assert await login_page.is_error_visible()

    async def test_login_with_empty_username(self, page: Page, base_url: str):
        """Test login with empty username"""
        # Arrange
        login_page = LoginPage(page)
        
        # Act
        await login_page.navigate(f"{base_url}/login")
        await login_page.fill_text(login_page.PASSWORD_INPUT, "password123")
        await login_page.click(login_page.LOGIN_BUTTON)
        
        # Assert - Add assertion based on your application behavior
        # assert await login_page.is_error_visible()

    async def test_page_title(self, page: Page, base_url: str):
        """Test login page title"""
        # Arrange
        login_page = LoginPage(page)
        
        # Act
        await login_page.navigate(f"{base_url}/login")
        title = await login_page.get_title()
        
        # Assert
        assert "Login" in title or "login" in title.lower()
