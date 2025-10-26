# API Setup Instructions

## Hugging Face API Key Setup

1. **Get your API key:**
   - Go to https://huggingface.co/settings/tokens
   - Create a new token with "Read" permissions
   - Copy the token

2. **Add the API key to your environment:**
   - Create a `.env` file in the root of your project (same level as `app.json`)
   - Add this line to the `.env` file:
   ```
   EXPO_PUBLIC_HUGGING_FACE_API_KEY=your_actual_api_key_here
   ```

3. **Restart your development server:**
   - Stop the current server (Ctrl+C)
   - Run `npx expo start` again

## What happens without an API key?

If no API key is provided, the app will:
- Show a warning in the console
- Use demo/placeholder data for plan generation
- Still generate plans with mock floor plans and 3D visualizations
- Work fully for testing and demonstration purposes

## Troubleshooting

- **"API key is not configured"**: Make sure your `.env` file exists and has the correct variable name
- **"Network error"**: Check your internet connection and API key validity
- **Plans not showing**: The app should still generate demo plans even without an API key

## Current Status

The app is designed to work in both modes:
- **With API key**: Real AI-generated floor plans
- **Without API key**: Demo plans with placeholder images

Both modes will save plans to your device and show them in the Plans screen.
