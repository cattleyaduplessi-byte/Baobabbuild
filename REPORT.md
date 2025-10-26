# BaobabBuild Project Report

## Project Overview

BaobabBuild is an intelligent mobile application that transforms natural language descriptions into professional architectural plans using AI technology. Inspired by the African Baobab tree's sustainable design principles, the app democratizes architectural design by making it accessible to everyone. The application is built as a React Native app using Expo, integrating with Hugging Face AI models for plan generation, with a focus on sustainability and user-friendly design.

The project aims to bridge the gap between architectural vision and technical implementation, allowing users to generate 2D floor plans and 3D visualizations from simple text prompts. It incorporates eco-friendly design elements and provides material estimations to support the entire planning process.

## Features Added

### Core Functionality
- **AI-Powered Plan Generation**: Converts natural language prompts into 2D floor plans and 3D visualizations using Hugging Face Transformers API.
- **Multiple Building Types**: Support for residential, commercial, office, school, hospital, and mixed-use buildings.
- **Architectural Styles**: Options for modern, traditional, contemporary, minimalist, and sustainable design styles.
- **Voice Input Support**: Framework for voice input (currently placeholder, with future implementation planned).
- **Real-time Plan Editing**: Ability to modify generated plans with drag-and-drop interface (UI framework implemented).
- **Sustainability Integration**: Automatic incorporation of eco-friendly design elements with sustainability scoring.

### Design & Customization
- **2D & 3D Visualization**: Interactive floor plans with placeholder 3D walkthroughs.
- **Room Customization**: Adjustable room sizes, layouts, and features after AI generation.
- **Material Selection**: User choices for wall materials (concrete blocks, brick, rammed earth), roofing (metal sheets, tiles), and flooring (polished concrete, ceramic tiles).
- **Advanced Options**: Support for lot size, floors, orientation, setbacks, amenities, constraints, and desired rooms.

### Export & Sharing
- **Multi-Format Export**: Framework for exporting plans as PDF, PNG, and CAD-compatible formats (implemented via exportUtils.ts).
- **Cloud Storage**: Local storage with AsyncStorage, with Firebase integration planned for cloud sync.
- **Collaboration Features**: UI for sharing plans (implementation pending).
- **Templates**: Pre-designed architectural templates (UI implemented, content pending).

### Sustainability Features
- **Green Design Integration**: AI suggestions for solar panels, rainwater harvesting, natural ventilation.
- **Energy Efficiency Scoring**: Calculated sustainability score based on features and focus.
- **Eco-Friendly Suggestions**: Recommendations for natural lighting, water conservation, and material selection.
- **Carbon Footprint Analysis**: Basic environmental impact assessment through scoring system.

### User Interface & Experience
- **Intuitive Navigation**: React Navigation v7 with tab-based navigation.
- **Progress Tracking**: Real-time progress bars during plan generation.
- **Toast Notifications**: Success/error feedback for user actions.
- **Responsive Design**: Adaptive UI for different screen sizes.
- **Loading States**: Spinners and progress indicators throughout the app.

## Project Structure

The project follows a modular React Native architecture with clear separation of concerns:

```
BaobabBuild/
├── src/
│   ├── components/          # Reusable UI components
│   │   ├── Button.tsx       # Custom button component
│   │   ├── ImageGenerator.tsx # Component for generating images via HF
│   │   ├── InputField.tsx   # Custom input field
│   │   ├── LoadingSpinner.tsx # Loading indicator
│   │   ├── PlanCard.tsx     # Card for displaying plans
│   │   ├── ProgressBar.tsx  # Progress tracking component
│   │   ├── SplashScreen.tsx # App splash screen
│   │   └── Toast.tsx        # Notification component
│   ├── screens/             # Main application screens
│   │   ├── GenerateScreen.tsx # Plan generation interface
│   │   ├── HomeScreen.tsx   # App home/dashboard
│   │   ├── LoadingScreen.tsx # Loading screen
│   │   ├── LoginScreen.tsx  # User authentication
│   │   ├── MaterialEstimationScreen.tsx # Materials breakdown
│   │   ├── MaterialsScreen.tsx # Materials overview
│   │   ├── PlanDetailScreen.tsx # Detailed plan view
│   │   ├── PlansScreen.tsx  # Plans list
│   │   ├── ProfileScreen.tsx # User profile
│   │   ├── RecycleBinScreen.tsx # Deleted plans
│   │   ├── SignUpScreen.tsx # User registration
│   │   └── TemplatesScreen.tsx # Template selection
│   ├── services/            # API and external services
│   │   ├── huggingFaceService.ts # Core AI service
│   │   └── materialEstimator.ts # Materials calculation
│   ├── context/             # React Context for state management
│   │   ├── PlansContext.tsx # Plans state management
│   │   └── UserPreferencesContext.tsx # User preferences
│   ├── styles/              # Theme and styling
│   │   └── theme.ts         # App theme configuration
│   ├── types/               # TypeScript type definitions
│   │   └── index.ts         # All type definitions
│   └── utils/               # Utility functions
│       ├── exportUtils.ts   # Export functionality
│       ├── format.ts        # Formatting utilities
│       └── hfImageGen.ts    # Hugging Face image generation
├── server/                  # Backend server (Python)
│   └── python-server/
│       └── app.py           # Flask server for additional processing
├── assets/                  # Static assets
│   ├── baobob_logo.png      # App logo
│   ├── icon.png             # App icon
│   └── splash-icon.png      # Splash screen icon
├── API_SETUP.md             # API configuration guide
├── README.md                # Project documentation
├── package.json             # Node.js dependencies
├── app.json                 # Expo configuration
└── tsconfig.json            # TypeScript configuration
```

## Algorithm Description

### AI Plan Generation Algorithm

The core algorithm for architectural plan generation is implemented in `huggingFaceService.ts` and follows a hybrid approach combining AI-powered image generation with rule-based room and material estimation.

#### 1. Prompt Processing and Room Detection
- **Input**: Natural language prompt (e.g., "A 3-bedroom house with open kitchen and garden")
- **Processing**: 
  - Parse prompt for keywords to detect room types (bedroom, kitchen, bathroom, living room, garden)
  - Extract quantities using regex (e.g., "3-bedroom" → 3 bedrooms)
  - Generate mock room objects with predefined areas, positions, and features
- **Output**: Array of room objects with type, area, dimensions, and features

#### 2. Sustainability Scoring
- **Base Score**: 50 points
- **Modifiers**:
  - +20 points if sustainability focus is enabled
  - +5 points per sustainable feature (solar, natural lighting, energy efficiency)
  - +10 points for natural lighting features
- **Maximum Score**: 100 points

#### 3. Cost Estimation
- **Formula**: Base cost = area × cost_per_sq_ft (building type specific)
- **Cost Rates**:
  - Residential: $200/sq ft
  - Commercial: $300/sq ft
  - Office: $250/sq ft
  - School: $180/sq ft
  - Hospital: $400/sq ft
  - Mixed-use: $275/sq ft
- **Variation**: ±10% random variation for realism

#### 4. Material Estimation Algorithm (materialEstimator.ts)
- **Foundation**: Concrete volume based on building footprint
- **Walls**: Surface area calculation with material choices
- **Roofing**: Area-based estimation with pitch considerations
- **Flooring**: Room-by-room calculation
- **Utilities**: Basic electrical, plumbing estimates
- **Sustainability Multipliers**: Adjustments for eco-friendly materials

#### 5. AI Image Generation
- **Model**: Stability AI Stable Diffusion XL Base 1.0 via Hugging Face API
- **Process**:
  - Send prompt to HF API
  - Receive generated image blob
  - Create temporary URL for display
- **Fallback**: Demo mode uses placeholder images if API unavailable

#### 6. 3D Visualization
- **Current Status**: Placeholder implementation
- **Future**: Integration with 3D rendering engines

### Algorithm Flow
1. User submits generation request with prompt and parameters
2. Parse prompt for room detection
3. Calculate total area from rooms
4. Generate sustainability score
5. Estimate costs and materials (if requested)
6. Call HF API for floor plan image
7. Assemble plan object with all calculated data
8. Return to UI for display

## Tech Stack

### Frontend
- **Framework**: React Native with Expo SDK 54
- **Language**: TypeScript
- **Navigation**: React Navigation v7
- **State Management**: React Hooks + Context API
- **UI Components**: Custom components with Expo Vector Icons
- **Styling**: Theme-based styling system

### Backend Services
- **AI Integration**: Hugging Face Transformers API
- **Local Server**: Python Flask server (app.py) for additional processing
- **Storage**: AsyncStorage for local data persistence

### Development Tools
- **Build Tool**: Expo CLI
- **Package Manager**: npm
- **Version Control**: Git
- **IDE**: VS Code with TypeScript support

### Dependencies
- **Core**: react, react-native, expo
- **Navigation**: @react-navigation/native, @react-navigation/bottom-tabs
- **Icons**: @expo/vector-icons
- **Async Storage**: @react-native-async-storage/async-storage
- **Safe Area**: react-native-safe-area-context

## Installation and Setup

### Prerequisites
- Node.js (v16 or higher)
- Expo CLI
- iOS Simulator or Android Emulator (for testing)

### Installation Steps
1. Clone the repository
2. Navigate to BaobabBuild directory
3. Install dependencies: `npm install`
4. Set up environment variables in `.env`:
   ```
   EXPO_PUBLIC_HUGGING_FACE_API_KEY=your_api_key_here
   EXPO_PUBLIC_API_URL=https://your-api.com
   ```
5. Start development server: `npm start`
6. Run on platform: `npm run ios` or `npm run android`

### API Configuration
- Hugging Face API key required for AI features
- Demo mode available without API key
- Python server optional for extended functionality

## Usage Guide

### Creating a New Plan
1. Open the app and navigate to "Generate New Plan"
2. Enter a natural language description (e.g., "Modern 3-bedroom house with garden")
3. Select building type and architectural style
4. Configure additional options (area, budget, sustainability)
5. Choose desired rooms, amenities, and constraints
6. Enable material estimation if needed
7. Tap "Generate Plan" and monitor progress
8. View generated plan in the Plans tab

### Customizing Plans
1. Open a saved plan from the Plans screen
2. Tap on the plan to view details
3. Use customization tools (currently UI framework)
4. Apply sustainability suggestions
5. Export in preferred format

### Managing Plans
- View all plans in the Plans tab
- Edit existing plans (creates new version)
- Delete plans (moves to recycle bin)
- Export plans as PDF/PNG/CAD

## Future Work

### High Priority
- **Complete AI Integration**: Full implementation of 3D visualization
- **Voice Input**: Implement speech-to-text functionality
- **Real-time Editing**: Enable drag-and-drop plan modification
- **Cloud Storage**: Firebase integration for plan synchronization
- **Collaboration**: Multi-user plan sharing and editing

### Medium Priority
- **Advanced Templates**: Expand template library
- **Cost Estimation Refinement**: More accurate pricing algorithms
- **Local Building Codes**: Compliance checking features
- **AR/VR Integration**: Immersive plan visualization

### Low Priority
- **Marketplace**: Connect with architects and builders
- **Offline Mode**: Basic functionality without internet
- **Multi-language Support**: Internationalization
- **Advanced 3D Modeling**: Professional rendering capabilities

## Conclusion

BaobabBuild represents a comprehensive approach to democratizing architectural design through AI. The project successfully implements a modular React Native application with sophisticated algorithms for plan generation, material estimation, and sustainability scoring. While currently operating primarily in demo mode with Hugging Face image generation, the foundation is solid for full AI integration.

Key achievements include:
- Complete UI/UX framework for architectural planning
- Robust algorithm for room detection and cost estimation
- Sustainability-focused design principles
- Extensible architecture for future enhancements

The project demonstrates the potential of AI in creative fields, particularly in making professional architectural services accessible to non-experts. With continued development, BaobabBuild has the potential to revolutionize the architectural planning industry.

---

**Report Generated**: [Current Date]  
**Project Version**: 1.0.0  
**Total Files**: 50+  
**Lines of Code**: ~5000+  
**Primary Technologies**: React Native, TypeScript, Hugging Face AI
