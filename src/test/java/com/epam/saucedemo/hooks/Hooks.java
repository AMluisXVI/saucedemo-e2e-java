package com.epam.saucedemo.hooks;

import com.epam.saucedemo.driver.DriverManager;
import io.cucumber.java.After;
import io.cucumber.java.Before;
import io.cucumber.java.Scenario;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;
import org.openqa.selenium.OutputType;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.WebDriverException;

/** Cucumber hooks: code that runs by itself before and after every scenario. */
public class Hooks {

    private static final Logger LOG = LogManager.getLogger(Hooks.class);

    // Before each scenario: a new, clean browser, so no scenario depends on another one
    @Before
    public void startBrowser(Scenario scenario) {
        // startDriver sets the [BROWSER] log tag, so it goes first
        DriverManager.startDriver();
        LOG.info("=== Scenario started: {} ===", scenario.getName());
    }

    // After each scenario: a screenshot for the report if it failed, then the browser always closes
    @After
    public void closeBrowser(Scenario scenario) {
        try {
            if (scenario.isFailed() && DriverManager.hasDriver()) {
                byte[] screenshot = ((TakesScreenshot) DriverManager.getDriver()).getScreenshotAs(OutputType.BYTES);
                scenario.attach(screenshot, "image/png", "Failure screenshot");
            }
        } catch (WebDriverException e) {
            // A failed screenshot only gets a warning, so it does not hide the real error of the scenario
            LOG.warn("Could not take failure screenshot: {}", e.getMessage());
        } finally {
            DriverManager.quitDriver();
            LOG.info("=== Scenario finished: {} -> {} ===", scenario.getName(), scenario.getStatus());
        }
    }
}
