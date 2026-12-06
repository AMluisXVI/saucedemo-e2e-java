package com.epam.saucedemo.pages;

import com.epam.saucedemo.config.Config;
import org.openqa.selenium.By;
import org.openqa.selenium.TimeoutException;
import org.openqa.selenium.WebDriver;

/** Page object for the login page, the first page of the site. */
public class LoginPage extends BasePage {

    // All locators are private: only this page knows where its elements are
    private static final By USERNAME = By.cssSelector("[data-test='username']");
    private static final By PASSWORD = By.cssSelector("[data-test='password']");
    private static final By LOGIN_BUTTON = By.cssSelector("[data-test='login-button']");

    public LoginPage(WebDriver driver) {
        super(driver);
    }

    /** Opens the site and waits for the username field. Returns this same page, so calls can be chained. */
    public LoginPage open() {
        log.info("Opening {}", Config.baseUrl());
        try {
            driver.get(Config.baseUrl());
        } catch (TimeoutException e) {
            // A load stuck on the network or a busy machine is not an app failure: try once more, then fail.
            log.warn("Page load timed out, retrying once");
            driver.get(Config.baseUrl());
        }
        waitVisible(USERNAME);
        return this;
    }

    /** Types the user and password and clicks Login. If the site rejects the login, the step fails with its message. */
    public InventoryPage loginAs(String username, String password) {
        log.info("Logging in as '{}'", username);
        type(USERNAME, username);
        type(PASSWORD, password);
        click(LOGIN_BUTTON);
        waitForPageOrFail("inventory.html", "Login");
        return new InventoryPage(driver);
    }
}
