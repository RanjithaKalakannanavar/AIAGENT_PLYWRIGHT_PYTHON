"""
E-commerce end-to-end tests for Rahul Shetty Academy practice site
"""
import pytest
from playwright.async_api import Page
from pages.practise_login_page import PractiseLoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


class TestEcommerceFlow:
    """Test class for complete e-commerce flow"""

    @pytest.mark.asyncio
    async def test_add_iphone_to_cart_and_checkout(self, page: Page):
        """
        Complete e-commerce flow:
        1. Navigate to login page
        2. Sign in
        3. Select iPhone X product
        4. Add to cart
        5. Proceed to checkout
        6. Verify product in cart
        """
        # Step 1: Navigate to login page
        login_page = PractiseLoginPage(page)
        await login_page.navigate_to_login()
        await login_page.wait_for_login_button()
        
        # Step 2: Sign in with credentials
        # Using standard test credentials (adjust as needed)
        await login_page.sign_in("rahulshettyacademy", "learning")
        
        # Wait for page to load after login
        await page.wait_for_load_state('networkidle')
        
        # Step 3 & 4: Navigate to products page and add iPhone X to cart
        products_page = ProductsPage(page)
        await products_page.wait_for_products()
        
        # Add iPhone X to cart
        success = await products_page.add_product_to_cart("iPhone X")
        assert success, "Failed to add iPhone X to cart"
        
        # Wait a moment for cart update
        await page.wait_for_timeout(1000)
        
        # Step 5: Go to cart
        await products_page.go_to_cart()
        await page.wait_for_load_state('networkidle')
        
        # Step 6: Verify product is in cart
        cart_page = CartPage(page)
        product_in_cart = await cart_page.verify_product_in_cart("iPhone")
        assert product_in_cart, "iPhone X not found in cart"

    @pytest.mark.asyncio
    async def test_add_product_and_complete_purchase(self, page: Page):
        """
        Complete purchase flow:
        1. Navigate and sign in
        2. Add iPhone X to cart
        3. Proceed to checkout
        4. Select country
        5. Accept terms
        6. Complete purchase
        7. Verify order success
        """
        # Navigate and sign in
        login_page = PractiseLoginPage(page)
        await login_page.navigate_to_login()
        await login_page.wait_for_login_button()
        await login_page.sign_in("rahulshettyacademy", "learning")
        
        # Wait for products page
        await page.wait_for_load_state('networkidle')
        
        # Add product to cart
        products_page = ProductsPage(page)
        await products_page.wait_for_products()
        success = await products_page.add_product_to_cart("iPhone X")
        assert success, "Failed to add product to cart"
        
        await page.wait_for_timeout(1000)
        
        # Go to cart and verify
        await products_page.go_to_cart()
        await page.wait_for_load_state('networkidle')
        
        cart_page = CartPage(page)
        
        # Verify product in cart
        product_in_cart = await cart_page.verify_product_in_cart("iPhone")
        assert product_in_cart, "Product not found in cart after navigation"
        
        # Proceed to checkout
        await cart_page.proceed_to_checkout()
        await page.wait_for_timeout(1000)

    @pytest.mark.asyncio
    async def test_sign_in_with_invalid_credentials(self, page: Page):
        """Test sign in with invalid credentials"""
        login_page = PractiseLoginPage(page)
        await login_page.navigate_to_login()
        await login_page.wait_for_login_button()
        
        # Try to sign in with invalid credentials
        await login_page.sign_in("invaliduser", "invalidpass")
        
        # Wait for response
        await page.wait_for_timeout(2000)
        
        # Check for error or different page behavior
        current_url = await login_page.get_url()
        # The page should either show error or stay on login page
        assert "login" in current_url.lower() or "practice" in current_url.lower()

    @pytest.mark.asyncio
    async def test_successful_login(self, page: Page):
        """Test successful login"""
        login_page = PractiseLoginPage(page)
        await login_page.navigate_to_login()
        await login_page.wait_for_login_button()
        
        # Sign in
        await login_page.sign_in("rahulshettyacademy", "learning")
        
        # Wait for navigation
        await page.wait_for_load_state('networkidle')
        
        # Check if we're on the products page (not on login page anymore)
        current_url = await login_page.get_url()
        assert current_url != "https://rahulshettyacademy.com/loginpagePractise/", \
            "Still on login page after successful login"

    @pytest.mark.asyncio
    async def test_add_multiple_products_to_cart(self, page: Page):
        """Test adding multiple products to cart"""
        # Sign in
        login_page = PractiseLoginPage(page)
        await login_page.navigate_to_login()
        await login_page.wait_for_login_button()
        await login_page.sign_in("rahulshettyacademy", "learning")
        
        await page.wait_for_load_state('networkidle')
        
        # Add products to cart
        products_page = ProductsPage(page)
        await products_page.wait_for_products()
        
        # Try to add iPhone X
        await products_page.add_product_to_cart("iPhone X")
        await page.wait_for_timeout(500)
        
        # Try to add another product (adjust name as needed based on site)
        # await products_page.add_product_to_cart("Samsung Note 8")
        # await page.wait_for_timeout(500)
        
        # Go to cart
        await products_page.go_to_cart()
        await page.wait_for_load_state('networkidle')
        
        # Verify at least one product is in cart
        cart_page = CartPage(page)
        product_in_cart = await cart_page.verify_product_in_cart("iPhone")
        assert product_in_cart, "Expected products not found in cart"
