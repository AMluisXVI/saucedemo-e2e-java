package com.epam.saucedemo.driver;

import java.util.Arrays;

/** The browsers this project supports. An enum is a fixed list: a misspelled name in the code does not compile. */
public enum Browser {
    CHROME, FIREFOX;

    /** Turns text such as "chrome" or "Firefox" into the enum value, ignoring upper or lower case. */
    public static Browser from(String name) {
        return Arrays.stream(values())
                .filter(b -> b.name().equalsIgnoreCase(name))
                .findFirst()
                // Unknown name: the error lists the valid ones
                .orElseThrow(() -> new IllegalArgumentException(
                        "Unsupported browser '" + name + "'. Supported: " + Arrays.toString(values())));
    }
}
