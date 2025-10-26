module.exports = {
  root: true,
  extends: ['universe/native', 'plugin:react-hooks/recommended'],
  parserOptions: { ecmaVersion: 2023, sourceType: 'module' },
  settings: { react: { version: 'detect' } },
  rules: {
    'import/order': ['error', { 'newlines-between': 'always', alphabetize: { order: 'asc' } }],
    'react/jsx-boolean-value': ['warn', 'never'],
  },
};
