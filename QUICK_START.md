# BaobabBuild - Quick Start Guide

## 🚀 Quick Setup

### Option 1: Automatic Setup (Recommended)
```bash
# Run the startup script
start-project.bat
```

### Option 2: Manual Setup

#### 1. Start Backend
```bash
cd backend
npm install
cp env.example .env
# Edit .env with your API keys
npm run dev
```

#### 2. Start Frontend (in new terminal)
```bash
npm install
npm start
```

## 📋 Prerequisites

1. **Node.js** (v16 or higher)
2. **MongoDB** (local or cloud)
3. **API Keys** (optional for demo mode):
   - Hugging Face API key
   - Cloudinary credentials

## 🔧 Configuration

### Backend Environment (.env)
```env
PORT=5000
NODE_ENV=development
MONGODB_URI=mongodb://localhost:27017/baobab-build
JWT_SECRET=your-super-secret-jwt-key-here
HUGGING_FACE_API_KEY=your-hugging-face-api-key-here
CLOUDINARY_CLOUD_NAME=your-cloudinary-cloud-name
CLOUDINARY_API_KEY=your-cloudinary-api-key
CLOUDINARY_API_SECRET=your-cloudinary-api-secret
```

## 🌐 Access Points

- **Frontend**: http://localhost:8082
- **Backend API**: http://localhost:5000
- **API Health**: http://localhost:5000/health

## 🎯 Features

✅ **AI-Powered Plan Generation**
✅ **3D Visualization**
✅ **Material Estimation**
✅ **Sustainability Analysis**
✅ **User Authentication**
✅ **Plan Management**
✅ **Cost Estimation**

## 🐛 Troubleshooting

### Common Issues:

1. **Port already in use**
   - Change ports in package.json and app.json

2. **MongoDB connection error**
   - Ensure MongoDB is running
   - Check MONGODB_URI in .env

3. **API key errors**
   - App works in demo mode without API keys
   - Add keys to .env for full functionality

## 📱 Mobile Development

```bash
# iOS
npm run ios

# Android
npm run android
```

## 🔗 API Documentation

See `backend/README.md` for complete API documentation.

## 🆘 Support

If you encounter issues:
1. Check the console logs
2. Verify all dependencies are installed
3. Ensure MongoDB is running
4. Check your .env configuration