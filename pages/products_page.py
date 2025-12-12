"""
E-commerce Products Page Object
"""
from pages.base_page import BasePage
from playwright.async_api import Page


class ProductsPage(BasePage):
    """Page object for e-commerce products page"""

    # Selectors
    PRODUCTS_CONTAINER = '.product-container'
    PRODUCT_NAME = 'h4.product-name'
    ADD_TO_CART_BUTTON = 'button.btn-info'
    CART_ICON = 'a[href*="cart"]'
    SUCCESS_MESSAGE = '.alert-success'

    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    async def wait_for_products(self, timeout: int = 5000) -> None:
        """Wait for products to load"""
        await self.wait_for_element(self.PRODUCTS_CONTAINER, timeout=timeout)

    async def get_product_by_name(self, product_name: str) -> dict:
        """Get product element by name"""
        # Find all products
        all_products = await self.page.query_selector_all(self.PRODUCTS_CONTAINER)
        
        for product in all_products:
            # Get product name within this product container
            name_element = await product.query_selector(self.PRODUCT_NAME)
            if name_element:
                name = await name_element.text_content()
                if product_name.lower() in name.lower():
                    return {"element": product, "name": name}
        
        return None

    async def add_product_to_cart(self, product_name: str) -> bool:
        """Add a product to cart by name"""
        product = await self.get_product_by_name(product_name)
        
        if product:
            # Find the add to cart button within the product container
            add_btn = await product["element"].query_selector(self.ADD_TO_CART_BUTTON)
            if add_btn:
                await add_btn.click()
                return True
        
        return False

    async def go_to_cart(self) -> None:
        """Navigate to cart"""
        # Try clicking cart icon or link
        cart_links = await self.page.query_selector_all('a')
        for link in cart_links:
            href = await link.get_attribute('href')
            if href and 'cart' in href.lower():
                await link.click()
                break

    async def is_success_message_visible(self) -> bool:
        """Check if success message is visible"""
        try:
            return await self.is_visible(self.SUCCESS_MESSAGE)
        except:
            return False

    async def get_success_message(self) -> str:
        """Get success message text"""
        try:
            return await self.get_text(self.SUCCESS_MESSAGE)
        except:
            return ""
