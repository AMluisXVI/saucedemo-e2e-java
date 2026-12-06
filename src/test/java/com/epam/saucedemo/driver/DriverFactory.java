package com.epam.saucedemo.driver;

import com.epam.saucedemo.config.Config;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.firefox.FirefoxDriver;
import org.openqa.selenium.firefox.FirefoxOptions;

import java.time.Duration;
import java.util.Map;

/**
 * Simple Factory: builds a configured WebDriver for the requested browser.
 * Drivers (chromedriver / geckodriver) are resolved by Selenium Manager, no manual setup needed.
 */
public final class DriverFactory {

    // Same window size on every machine, so the page always looks the same
    private static final String WINDOW_WIDTH = "1920";
    private static final String WINDOW_HEIGHT = "1080";
    // A page that takes longer than this to load fails the step
    private static final Duration PAGE_LOAD_TIMEOUT = Duration.ofSeconds(30);

    // Private constructor: only the static method below is used
    private DriverFactory() {
    }

    /** Opens a new browser of the given type. The rest of the code only sees the WebDriver interface. */
    public static WebDriver create(Browser browser) {
        boolean headless = Config.headless();
        // All settings go in the options: a step that fails after startup would leave the browser open.
        // Explicit waits only (see BasePage); implicit waits stay at 0 so they never mix.
        return switch (browser) {
            case CHROME -> new ChromeDriver(chromeOptions(headless));
            case FIREFOX -> new FirefoxDriver(firefoxOptions(headless));
        };
    }

    /** Chrome settings: page load limit, window size, no password popup and, if asked, no window. */
    private static ChromeOptions chromeOptions(boolean headless) {
        ChromeOptions options = new ChromeOptions();
        options.setPageLoadTimeout(PAGE_LOAD_TIMEOUT);
        options.addArguments("--window-size=" + WINDOW_WIDTH + "," + WINDOW_HEIGHT);
        // Chrome's "change your password" leak-detection popup blocks clicks after logging in with demo credentials.
        options.setExperimentalOption("prefs", Map.of(
                "credentials_enable_service", false,
                "profile.password_manager_enabled", false,
                "profile.password_manager_leak_detection", false));
        if (headless) {
            options.addArguments("--headless=new");
        }
        return options;
    }

    /** Firefox settings: the same page load limit and window size and, if asked, no window. */
    private static FirefoxOptions firefoxOptions(boolean headless) {
        FirefoxOptions options = new FirefoxOptions();
        options.setPageLoadTimeout(PAGE_LOAD_TIMEOUT);
        options.addArguments("--width=" + WINDOW_WIDTH, "--height=" + WINDOW_HEIGHT);
        if (headless) {
            options.addArguments("-headless");
        }
        return options;
    }
}
