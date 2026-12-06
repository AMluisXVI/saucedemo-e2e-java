package com.epam.saucedemo.runners;

import com.epam.saucedemo.driver.DriverManager;
import io.cucumber.testng.AbstractTestNGCucumberTests;
import io.cucumber.testng.CucumberOptions;
import org.testng.annotations.BeforeClass;
import org.testng.annotations.Optional;
import org.testng.annotations.Parameters;

// Where the feature files are, where the steps and hooks are (glue), and which reports to write
@CucumberOptions(
        features = "classpath:features",
        glue = {"com.epam.saucedemo.steps", "com.epam.saucedemo.hooks"},
        plugin = {"summary", "io.qameta.allure.cucumber7jvm.AllureCucumber7Jvm"})
// Entry point: AbstractTestNGCucumberTests turns every Cucumber scenario into a TestNG test
public class CucumberTestRunner extends AbstractTestNGCucumberTests {

    /**
     * testng.xml passes the browser; without it (IDE run) the "browser" config value is used.
     * Not named "browser": TestNG lets -Dbrowser replace the parameter, which would run both tests on one browser.
     */
    @BeforeClass
    @Parameters("suiteBrowser")
    public void selectBrowser(@Optional String browser) {
        if (browser != null) {
            DriverManager.setBrowser(browser);
        }
    }
}
