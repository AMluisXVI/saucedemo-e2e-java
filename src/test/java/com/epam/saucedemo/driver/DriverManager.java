package com.epam.saucedemo.driver;

import com.epam.saucedemo.config.Config;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;
import org.apache.logging.log4j.ThreadContext;
import org.openqa.selenium.WebDriver;

/**
 * Holds one WebDriver per thread, so Chrome and Firefox can run in parallel without sharing state.
 */
public final class DriverManager {

    private static final Logger LOG = LogManager.getLogger(DriverManager.class);
    // ThreadLocal works like a locker per thread: each thread only sees its own value.
    // The browser starts as the "browser" value of config.properties until the runner sets it.
    private static final ThreadLocal<Browser> BROWSER = ThreadLocal.withInitial(() -> Browser.from(Config.get("browser")));
    private static final ThreadLocal<WebDriver> DRIVER = new ThreadLocal<>();

    // Private constructor: only static methods are used
    private DriverManager() {
    }

    /** Called by the runner with the browser from testng.xml. */
    public static void setBrowser(String name) {
        BROWSER.set(Browser.from(name));
    }

    public static Browser getBrowser() {
        return BROWSER.get();
    }

    /** Opens the browser for this thread. Called before every scenario. */
    public static void startDriver() {
        // Set here (not in setBrowser) so IDE runs without testng.xml also get the [BROWSER] log tag
        ThreadContext.put("browser", getBrowser().name());
        LOG.info("Starting {} (headless={})", getBrowser(), Config.headless());
        DRIVER.set(DriverFactory.create(getBrowser()));
    }

    /** Returns this thread's browser, with a clear error instead of a NullPointerException if it was never started. */
    public static WebDriver getDriver() {
        WebDriver driver = DRIVER.get();
        if (driver == null) {
            throw new IllegalStateException("WebDriver is not started for this thread");
        }
        return driver;
    }

    public static boolean hasDriver() {
        return DRIVER.get() != null;
    }

    /** Closes this thread's browser. finally empties the locker even if quit() fails. */
    public static void quitDriver() {
        WebDriver driver = DRIVER.get();
        if (driver != null) {
            LOG.info("Closing {}", getBrowser());
            try {
                driver.quit();
            } finally {
                DRIVER.remove();
            }
        }
    }
}
