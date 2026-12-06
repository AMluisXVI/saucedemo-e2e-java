package com.epam.saucedemo.config;

import java.io.IOException;
import java.io.InputStream;
import java.io.UncheckedIOException;
import java.util.Properties;

/**
 * Reads the settings from config.properties (base URL, password, browser, headless, timeout).
 * A value passed on the command line with -Dkey=value wins over the file,
 * for example: mvn clean test -Dheadless=true
 */
public final class Config {

    // Loaded once, the first time any method of this class is used
    private static final Properties PROPERTIES = load();

    // Private constructor: this is a utility class, nobody needs to create a Config object
    private Config() {
    }

    /** Returns the value of a key: first from -D, then from the file. Fails with a clear message if it is missing. */
    public static String get(String key) {
        String value = System.getProperty(key, PROPERTIES.getProperty(key));
        if (value == null) {
            throw new IllegalStateException("Missing configuration key: " + key);
        }
        return value.trim();
    }

    // One small method per setting, already converted to the right type (text, true/false or number)

    public static String baseUrl() {
        return get("base.url");
    }

    public static String password() {
        return get("password");
    }

    public static boolean headless() {
        return Boolean.parseBoolean(get("headless"));
    }

    public static int timeoutSeconds() {
        return Integer.parseInt(get("timeout.seconds"));
    }

    /** Reads config.properties from src/test/resources. try-with-resources closes the file even if reading fails. */
    private static Properties load() {
        Properties properties = new Properties();
        try (InputStream in = Config.class.getClassLoader().getResourceAsStream("config.properties")) {
            if (in == null) {
                throw new IllegalStateException("config.properties not found on the classpath");
            }
            properties.load(in);
        } catch (IOException e) {
            throw new UncheckedIOException("Cannot read config.properties", e);
        }
        return properties;
    }
}
