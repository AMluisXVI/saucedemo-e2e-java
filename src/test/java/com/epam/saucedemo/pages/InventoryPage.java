package com.epam.saucedemo.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;

import java.math.BigDecimal;

/** Page object for the product catalog shown after login. */
public class InventoryPage extends BasePage {

    private static final By TITLE = By.cssSelector("[data-test='title']");
    private static final By CART_LINK = By.cssSelector("[data-test='shopping-cart-link']");
    // The red number on the cart icon
    private static final By CART_BADGE = By.cssSelector("[data-test='shopping-cart-badge']");
    // Product card located by its visible name, so tests read like the feature file.
    // %s is replaced by the product name, so one locator works for every product.
    private static final String PRODUCT_CARD =
            "//div[@data-test='inventory-item'][.//div[@data-test='inventory-item-name' and normalize-space()='%s']]";
    // These three are searched inside one card. The dot in ".//button" means "start from this card".
    private static final By CARD_PRICE = By.cssSelector("[data-test='inventory-item-price']");
    private static final By CARD_ADD_BUTTON = By.xpath(".//button[starts-with(@data-test,'add-to-cart')]");
    private static final By CARD_REMOVE_BUTTON = By.xpath(".//button[starts-with(@data-test,'remove')]");

    public InventoryPage(WebDriver driver) {
        super(driver);
        waitVisible(TITLE);
    }

    public String title() {
        return textOf(TITLE);
    }

    /** Adds the product and returns the price shown on its card. */
    public BigDecimal addToCart(String productName) {
        WebElement card = waitVisible(By.xpath(String.format(PRODUCT_CARD, productName)));
        BigDecimal price = parsePrice(card.findElement(CARD_PRICE).getText());
        log.info("Adding '{}' ({}) to the cart", productName, price);
        card.findElement(CARD_ADD_BUTTON).click();
        // The button turns into "Remove" when the product is in the cart: that confirms the click worked
        wait.until(d -> !card.findElements(CARD_REMOVE_BUTTON).isEmpty());
        return price;
    }

    /** The number on the cart icon. When the cart is empty there is no number, so it returns 0. */
    public int cartBadgeCount() {
        return driver.findElements(CART_BADGE).isEmpty() ? 0 : Integer.parseInt(textOf(CART_BADGE));
    }

    /** Clicks the cart icon and returns the cart page. */
    public CartPage openCart() {
        log.info("Opening the cart");
        click(CART_LINK);
        return new CartPage(driver);
    }
}
