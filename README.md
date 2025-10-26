# Baobab Build - AI-Powered Architectural Design

Baobab Build is an intelligent mobile application that transforms natural language descriptions into professional architectural plans using AI technology. Inspired by the African Baobab tree's sustainable design principles, the app democratizes architectural design by making it accessible to everyone.

## 🌟 Features

### Core Functionality
- **AI-Powered Plan Generation**: Convert natural language prompts into 2D floor plans and 3D visualizations
- **Multiple Building Types**: Support for residential, commercial, office, school, and mixed-use buildings
- **Architectural Styles**: Modern, traditional, contemporary, minimalist, and sustainable design options
- **Voice Input**: Speak your vision and let AI understand your requirements

### Design & Customization
- **2D & 3D Visualization**: Interactive floor plans with optional 3D walkthroughs
- **Room Customization**: Adjust room sizes, layouts, and features after AI generation
- **Real-time Editing**: Modify plans with intuitive drag-and-drop interface
- **Sustainability Focus**: Eco-friendly design suggestions and energy efficiency recommendations

### Export & Sharing
- **Multi-Format Export**: Export plans as PDF, PNG, and CAD-compatible formats
- **Cloud Storage**: Save and sync plans across devices with version control
- **Collaboration**: Share plans with architects, builders, and contractors
- **Templates**: Browse and use pre-designed architectural templates

### Sustainability Features
- **Green Design Integration**: Automatic incorporation of sustainable design elements
- **Energy Efficiency Scoring**: AI-powered sustainability assessment
- **Eco-Friendly Suggestions**: Recommendations for solar panels, rainwater harvesting, natural ventilation
- **Carbon Footprint Analysis**: Environmental impact assessment of designs

## 🚀 Getting Started

### Prerequisites
- Node.js (v16 or higher)
- Expo CLI
- iOS Simulator or Android Emulator (for testing)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/baobabbuild.git
   cd baobabbuild
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   HUGGING_FACE_API_KEY=your_hugging_face_api_key
   EXPO_PUBLIC_API_URL=your_api_url
   ```

4. **Start the development server**
   ```bash
   npm start
   ```

5. **Run on device/simulator**
   ```bash
   # iOS
   npm run ios
   
   # Android
   npm run android
   
   # Web
   npm run web
   ```

## 🏗️ Architecture

### Tech Stack
- **Frontend**: React Native with Expo SDK 54
- **Backend**: Python Flask API server
- **Navigation**: React Navigation v7
- **State Management**: React Hooks + Context API
- **AI Integration**: Hugging Face Transformers API
- **Storage**: AsyncStorage for local data, Firebase for cloud sync
- **Export**: Expo FileSystem and Sharing APIs

### Backend API

The backend is built with Python Flask and provides the following endpoints:

#### Health Check
- **GET** `/health`
- Returns server status and timestamp

#### Plan Generation
- **POST** `/generate-plan`
- Body: `{"prompt": "description of the building"}`
- Returns: Generated architectural plan with rooms, dimensions, and layout

#### Material Estimation
- **POST** `/estimate-materials`
- Body: `{"totalAreaSqFt": 2000, "buildingType": "residential"}`
- Returns: Material list with quantities, costs, and suppliers

#### Image Generation
- **POST** `/generate-image`
- Body: `{"prompt": "description for image generation"}`
- Returns: Generated architectural visualization image

#### Plans Management
- **GET** `/api/plans` - Retrieve all plans
- **POST** `/api/plans` - Create a new plan
- **GET** `/api/plans/{id}` - Get specific plan
- **PUT** `/api/plans/{id}` - Update plan
- **DELETE** `/api/plans/{id}` - Delete plan

### Running the Backend

1. Navigate to the server directory:
   ```bash
   cd server/python-server
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables (create `.env` file):
   ```env
   HUGGING_FACE_API_KEY=your_api_key_here
   FLASK_ENV=development
   ```

4. Run the server:
   ```bash
   python app.py
   ```

The server will start on `http://localhost:5001` (or the port specified by the `FLASK_PORT` environment variable)

### Project Structure
```
src/
├── components/          # Reusable UI components
│   ├── Button.tsx
│   ├── InputField.tsx
│   └── PlanCard.tsx
├── screens/            # Main application screens
│   ├── HomeScreen.tsx
│   ├── GenerateScreen.tsx
│   ├── PlansScreen.tsx
│   ├── ProfileScreen.tsx
│   └── PlanDetailScreen.tsx
├── services/           # API and external services
│   └── huggingFaceService.ts
├── styles/             # Theme and styling
│   └── theme.ts
├── types/              # TypeScript type definitions
│   └── index.ts
└── utils/              # Utility functions
    └── exportUtils.ts
```

## 🤖 AI Integration

### Hugging Face Models
The app integrates with several Hugging Face models for different aspects of plan generation:

1. **Text-to-Architecture**: Converts natural language descriptions to structured architectural requirements
2. **Floor Plan Generation**: Creates 2D architectural drawings
3. **3D Visualization**: Generates 3D models and renderings
4. **Sustainability Analysis**: Evaluates environmental impact and suggests improvements

### API Configuration
```typescript
// Configure your Hugging Face API key
const huggingFaceService = HuggingFaceService.getInstance('your_api_key');

// Generate a plan
const result = await huggingFaceService.generatePlan({
  prompt: "A modern 3-bedroom house with open kitchen",
  buildingType: BuildingType.RESIDENTIAL,
  style: ArchitecturalStyle.MODERN,
  sustainabilityFocus: true
});
```

## 📱 Usage

### Creating a New Plan
1. Open the app and tap "Generate New Plan"
2. Describe your vision using text or voice input
3. Select building type and architectural style
4. Add optional specifications (area, budget)
5. Enable sustainability focus for eco-friendly designs
6. Tap "Generate Plan" and wait for AI processing

### Customizing Plans
1. View your generated plan in the Plans tab
2. Tap on a plan to open detailed view
3. Use the customization tools to modify rooms and layouts
4. Apply sustainability suggestions for better environmental impact
5. Export in your preferred format

### Exporting and Sharing
1. Open any saved plan
2. Tap the "Export" button
3. Choose format: PDF, PNG, or CAD
4. Share via email, cloud storage, or social media

## 🌱 Sustainability Features

Baobab Build incorporates sustainable design principles inspired by the African Baobab tree:

- **Natural Lighting Optimization**: AI suggests optimal window placement
- **Energy Efficiency**: Recommends solar panel integration and insulation
- **Water Conservation**: Suggests rainwater harvesting systems
- **Material Selection**: Eco-friendly material recommendations
- **Ventilation Design**: Natural airflow optimization

## 🔧 Configuration

### Environment Variables
```env
# Required
HUGGING_FACE_API_KEY=your_api_key_here

# Optional
EXPO_PUBLIC_API_URL=https://your-api.com
EXPO_PUBLIC_FIREBASE_CONFIG=your_firebase_config
```

### Customization
- Modify `src/styles/theme.ts` to customize colors and styling
- Update `src/types/index.ts` to add new plan types or features
- Extend `src/services/huggingFaceService.ts` for additional AI models

## 🧪 Testing

```bash
# Run tests
npm test

# Run with coverage
npm run test:coverage

# Run E2E tests
npm run test:e2e
```

## 📦 Building for Production

### Android
```bash
# Build APK
expo build:android

# Build AAB
expo build:android --type app-bundle
```

### iOS
```bash
# Build for iOS
expo build:ios
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Hugging Face for providing AI models and API
- Expo team for the excellent development platform
- React Native community for continuous support
- African architectural traditions for design inspiration

## 📞 Support

For support, email support@baobabbuild.com or join our Discord community.

## 🗺️ Roadmap

- [ ] AR/VR integration for immersive plan visualization
- [ ] Cost estimation and material suggestions
- [ ] Local building codes compliance checking
- [ ] Marketplace for connecting with architects and builders
- [ ] Advanced 3D modeling and rendering
- [ ] Multi-language support
- [ ] Offline mode for basic functionality

---

**Baobab Build** - Democratizing architectural design through AI innovation 🌳





