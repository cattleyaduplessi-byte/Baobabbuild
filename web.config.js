// Web configuration for Expo web builds
const createExpoWebpackConfigAsync = require('@expo/webpack-config');

module.exports = async function (env, argv) {
  const config = await createExpoWebpackConfigAsync(
    {
      ...env,
      babel: {
        dangerouslyDisableTranspileModules: ['@expo/vector-icons']
      }
    },
    argv
  );

  // Customize the config before returning it.
  config.resolve.alias = {
    ...config.resolve.alias,
    // Add any custom aliases here
  };

  // Fix for web compatibility issues
  config.resolve.fallback = {
    ...config.resolve.fallback,
    "fs": false,
    "path": false,
    "os": false,
  };

  return config;
};

