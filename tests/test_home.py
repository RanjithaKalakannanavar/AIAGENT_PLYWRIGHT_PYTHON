"""
Home page tests using Page Object Model
"""
import pytest
from playwright.async_api import Page
from pages.home_page import HomePage
from pages.login_page import LoginPage


class TestHome:
    """Test class for home page functionality"""

    @pytest.fixture
    def base_url(self):
        """Base URL fixture"""
        return "http://localhost:3000"  # Update with your test URL

    async def test_welcome_message_visible(self, page: Page, base_url: str):
        """Test that welcome message is visible on home page"""
        # Arrange
        home_page = HomePage(page)
        
        # Act
        await home_page.navigate(f"{base_url}/home")
        
        # Assert
        assert await home_page.is_welcome_text_visible()

    async def test_logout_button_present(self, page: Page, base_url: str):
        """Test that logout button is present"""
        # Arrange
        home_page = HomePage(page)
        
        # Act
        await home_page.navigate(f"{base_url}/home")
        
        # Assert
        assert await home_page.is_user_logged_in()

    async def test_user_profile_visible(self, page: Page, base_url: str):
        """Test that user profile section is visible"""
        # Arrange
        home_page = HomePage(page)
        
        # Act
        await home_page.navigate(f"{base_url}/home")
        
        # Assert
        assert await home_page.is_user_profile_visible()

    async def test_logout_functionality(self, page: Page, base_url: str):
        """Test logout functionality"""
        # Arrange
        home_page = HomePage(page)
        
        # Act
        await home_page.navigate(f"{base_url}/home")
        await home_page.logout()
        
        # Assert - Check if redirected to login page
        current_url = await home_page.get_url()
        assert "login" in current_url.lower() or "auth" in current_url.lower()
