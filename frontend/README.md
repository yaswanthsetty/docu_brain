# Docu-Brain Frontend

Modern Next.js + React frontend for the Docu-Brain document intelligence platform.

## 🚀 Features

- **Modern UI/UX**: Built with Next.js 14, React 18, TypeScript, and Tailwind CSS
- **Real-time Chat**: Interactive chat interface with streaming responses
- **Document Upload**: Drag-and-drop PDF upload with progress tracking
- **Source Display**: View source documents with page numbers and excerpts
- **System Health**: Real-time backend health monitoring
- **Responsive Design**: Works seamlessly on desktop and mobile
- **Type Safety**: Full TypeScript support for better development experience

## 📋 Prerequisites

- Node.js 18+ and npm/yarn
- Backend services running (FastAPI, Qdrant, Ollama)

## 🛠️ Installation

1. Navigate to frontend directory:
```powershell
cd frontend
```

2. Install dependencies:
```powershell
npm install
```

3. Configure environment (optional):
```powershell
# Edit .env.local if your backend is not on localhost:8000
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🏃 Running the Frontend

### Development Mode
```powershell
npm run dev
```
Open http://localhost:3000 in your browser

### Production Build
```powershell
npm run build
npm start
```

### Quick Start (PowerShell)
```powershell
.\run_frontend.ps1
```

## 📁 Project Structure

```
frontend/
├── app/                    # Next.js App Router
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Home page
│   └── globals.css        # Global styles
├── components/            # React components
│   ├── ChatInterface.tsx  # Chat UI
│   ├── DocumentUpload.tsx # File upload
│   ├── SourceCard.tsx     # Source display
│   └── StatusIndicator.tsx # Health status
├── lib/                   # Utilities
│   └── api.ts            # API client
├── public/               # Static assets
├── package.json          # Dependencies
├── tsconfig.json         # TypeScript config
├── tailwind.config.js    # Tailwind config
└── next.config.js        # Next.js config
```

## 🎨 Tech Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **HTTP Client**: Axios
- **Markdown**: react-markdown

## 🔧 Configuration

### API URL
Set the backend URL in `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Tailwind Colors
Customize theme in `tailwind.config.js`:
- Primary: Indigo/Blue shades
- Secondary: Purple/Violet shades

## 📦 Key Components

### ChatInterface
- Real-time messaging
- Response time tracking
- Source document display
- Suggested questions

### DocumentUpload
- Drag-and-drop support
- File type validation
- Upload progress
- Success feedback

### StatusIndicator
- Backend health monitoring
- Service status (Qdrant, Ollama)
- Auto-refresh every 10s

## 🌐 API Integration

All API calls are handled through `lib/api.ts`:

```typescript
import { checkHealth, uploadDocument, askQuestion } from '@/lib/api';

// Check backend health
const health = await checkHealth();

// Upload PDF
const result = await uploadDocument(file);

// Ask question
const response = await askQuestion("What is this about?");
```

## 🎯 Usage

1. **Start Backend**: Ensure Docker services are running
2. **Launch Frontend**: Run `npm run dev`
3. **Upload Document**: Drag PDF to upload area
4. **Ask Questions**: Type questions in chat input
5. **View Sources**: Expand source cards to see references

## 🚢 Deployment

### Vercel (Recommended)
```bash
npm install -g vercel
vercel
```

### Docker
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

### Build & Export
```bash
npm run build
# Static files in .next/
```

## 🔒 Security

- No credentials stored in frontend
- Environment variables for configuration
- CORS handled by FastAPI backend
- Client-side validation only

## 🐛 Troubleshooting

**Backend not connecting:**
- Check `.env.local` has correct API URL
- Verify backend is running on port 8000
- Check CORS settings in FastAPI

**Build errors:**
- Clear `.next` folder: `rm -rf .next`
- Delete `node_modules`: `rm -rf node_modules`
- Reinstall: `npm install`

**TypeScript errors:**
- Run type check: `npx tsc --noEmit`
- Check `tsconfig.json` paths

## 📝 Development Tips

- Use `npm run lint` to check code quality
- Hot reload is enabled in dev mode
- Component isolation for easier testing
- TypeScript provides autocomplete

## 🤝 Contributing

1. Follow TypeScript strict mode
2. Use functional components with hooks
3. Implement proper error handling
4. Add loading states for async operations
5. Use Tailwind utility classes

## 📄 License

Same as parent project (Docu-Brain)

## 🔗 Links

- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Frontend Dev: http://localhost:3000

---

**Built with ❤️ using Next.js + React + TypeScript + Tailwind CSS**
