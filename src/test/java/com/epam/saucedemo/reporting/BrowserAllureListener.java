package com.epam.saucedemo.reporting;

import com.epam.saucedemo.driver.DriverManager;
import io.qameta.allure.listener.TestLifecycleListener;
import io.qameta.allure.model.Parameter;
import io.qameta.allure.model.TestResult;
import io.qameta.allure.util.ResultsUtils;

/**
 * Every scenario runs once per browser. Without this, Allure sees identical results from Chrome and Firefox
 * and merges them as retries. Registered via META-INF/services.
 */
public class BrowserAllureListener implements TestLifecycleListener {

    /** Allure calls this just before it saves each test result. */
    @Override
    public void beforeTestStop(TestResult result) {
        String browser = DriverManager.getBrowser().name();
        // Browser in the name, in the id that tells tests apart, as a parameter, and as a group in the Suites tab
        result.setName(result.getName() + " [" + browser + "]");
        result.setHistoryId(result.getHistoryId() + "-" + browser);
        result.getParameters().add(new Parameter().setName("browser").setValue(browser));
        result.getLabels().add(ResultsUtils.createParentSuiteLabel(browser));
    }
}
