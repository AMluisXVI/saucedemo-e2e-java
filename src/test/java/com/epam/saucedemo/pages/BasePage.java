package com.epam.saucedemo.pages;

import com.epam.saucedemo.config.Config;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.math.BigDecimal;
import java.time.Duration;
import java.util.List;

/**
 * Common waits and actions shared by every page object.
 * abstract: it is never used on its own, only through the page classes that extend it.
 */
public abstract class BasePage {

    // The red error box of the site. Several pages can show it, so it lives here.
    private static final By ERROR = By.cssSelector("[data-test='error']");

    // protected: the page classes that extend BasePage can use these three
    protected final Logger log = LogManager.getLogger(getClass());
    protected final WebDriver driver;
    protected final WebDriverWait wait;

    /** Keeps the browser and prepares an explicit wait with the timeout from config.properties (10 s). */
    protected BasePage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(Config.timeoutSeconds()));
    }

    /** Waits until the element is visible and returns it. */
    protected WebElement waitVisible(By locator) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(locator));
    }

    /** Waits until the element can be clicked, then clicks it. */
    protected void click(By locator) {
        wait.until(ExpectedConditions.elementToBeClickable(locator)).click();
    }

    /** Waits for the field, empties it and types the text. */
    protected void type(By locator, String text) {
        WebElement field = waitVisible(locator);
        field.clear();
        field.sendKeys(text);
    }

    /** Waits for the element and returns its text without spaces at the ends. */
    protected String textOf(By locator) {
        return waitVisible(locator).getText().trim();
    }

    /** Returns the text of every element that matches the locator, as a list. */
    protected List<String> textsOf(By locator) {
        return driver.findElements(locator).stream().map(e -> e.getText().trim()).toList();
    }

    /** Waits for the next page or the site's error box, and fails with the site's message if it is the error. */
    protected void waitForPageOrFail(String urlPart, String action) {
        // Whichever comes first: the URL of the next page, or the error box
        wait.until(ExpectedConditions.or(
                ExpectedConditions.urlContains(urlPart),
                ExpectedConditions.visibilityOfElementLocated(ERROR)));
        if (!driver.findElements(ERROR).isEmpty()) {
            throw new IllegalStateException(action + " rejected: " + textOf(ERROR));
        }
    }

    /** "$29.99", "Item total: $39.98" -> 29.99, 39.98 */
    protected static BigDecimal parsePrice(String text) {
        // Keep only digits and the dot. BigDecimal is exact with money; double can be a tiny bit off.
        String digits = text.replaceAll("[^0-9.]", "");
        if (digits.isEmpty()) {
            throw new IllegalArgumentException("No price found in text: '" + text + "'");
        }
        return new BigDecimal(digits);
    }
}
