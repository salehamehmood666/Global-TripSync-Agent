# Global Event & Resource Tracker - User Guide

## 📋 Overview

The Global Event & Resource Tracker is a sophisticated AI-powered web application that provides comprehensive travel intelligence for global events. It uses the Gemini 2.5 Flash API with Google Search grounding to analyze real-world events and provide actionable insights.

## 🎯 Real-World Use Case

**Scenario**: You're planning to attend a conference, festival, or major event in another country. You need to know:
- When and where the event is happening
- What the weather will be like
- How much things will cost in your currency
- Local customs and requirements

**Solution**: This agent synthesizes information from 4 specialized tools to give you a complete travel intelligence report in seconds.

## 🛠️ Four Tools Architecture

### 1. **Google Search Tool (REAL)**
- **Status**: ✅ Active via Gemini Grounding
- **Purpose**: Retrieves real-time event information
- **Data Provided**: 
  - Event dates and schedule
  - Venue details
  - Ticket information
  - Key highlights

### 2. **Weather API (SIMULATED)**
- **Status**: 🔄 Simulated by LLM
- **Purpose**: Weather forecasting for event location
- **Data Provided**:
  - Temperature ranges
  - Weather conditions
  - Packing suggestions
  - Best times to visit

### 3. **Currency Exchange API (SIMULATED)**
- **Status**: 🔄 Simulated by LLM
- **Purpose**: Financial planning and budgeting
- **Data Provided**:
  - Current exchange rates
  - Budget estimates
  - Payment methods
  - Cost of living insights

### 4. **Local Context API (SIMULATED)**
- **Status**: 🔄 Simulated by LLM
- **Purpose**: Cultural and practical information
- **Data Provided**:
  - Tipping customs
  - Travel requirements (visa, etc.)
  - Safety tips
  - Local etiquette

## 🚀 Getting Started

### Prerequisites
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Internet connection
- Gemini API Key from [Google AI Studio](https://makersuite.google.com/app/apikey)

### Setup Instructions

1. **Get Your API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account
   - Click "Create API Key"
   - Copy the key (keep it secure!)

2. **Open the Application**
   - Simply open `index.html` in your web browser
   - No installation or server required

3. **Enter Event Details**
   - **Event Name**: The conference, festival, or event you're attending
     - Example: "Web Summit 2025", "Coachella 2025", "CES 2025"
   - **Location**: City and country
     - Example: "Lisbon, Portugal", "Las Vegas, USA"
   - **Budget Currency**: Your home currency (3-letter code)
     - Example: USD, GBP, EUR, JPY, AUD
   - **Target Currency**: The local currency at the event
     - Example: EUR, USD, GBP
   - **API Key**: Paste your Gemini API key

4. **Generate Report**
   - Click "Generate Travel Intelligence Report"
   - Wait 5-10 seconds for analysis
   - Review comprehensive results

## 📊 Understanding the Output

### Report Structure

The agent generates a structured report with four main sections:

#### 1. **Event Summary Card** 🎫
- **Tool Used**: Google Search (Real data)
- **Information**: Current, verified event details
- **What to Look For**:
  - Exact dates and times
  - Venue address
  - Ticket availability
  - Key speakers/performers

#### 2. **Weather Forecast Card** ☁️
- **Tool Used**: Weather API (Simulated)
- **Information**: Expected weather conditions
- **What to Look For**:
  - Temperature ranges
  - Rain/sun forecast
  - Packing recommendations
  - Best outfit choices

#### 3. **Financial & Local Context Card** 💰
- **Tools Used**: Currency API + Local Context API (Simulated)
- **Information**: Financial planning and cultural insights
- **What to Look For**:
  - Exchange rate (your currency → local currency)
  - Daily budget estimates
  - Tipping expectations
  - Payment methods (cash vs card)
  - Local customs to respect

#### 4. **Sources & Citations** 📚
- **Real URLs**: All sources used by Google Search
- **Verification**: Click links to verify information
- **Transparency**: Full source attribution

## 💡 Example Use Cases

### Example 1: Business Conference
```
Event Name: Web Summit 2025
Location: Lisbon, Portugal
Budget Currency: USD
Target Currency: EUR
```
**Result**: Full breakdown of conference dates, Lisbon weather in November, USD to EUR conversion, Portuguese tipping culture.

### Example 2: Music Festival
```
Event Name: Coachella 2025
Location: Indio, California
Budget Currency: GBP
Target Currency: USD
```
**Result**: Festival schedule, desert weather conditions, GBP to USD rates, California travel requirements.

### Example 3: Tech Expo
```
Event Name: CES 2025
Location: Las Vegas, USA
Budget Currency: EUR
Target Currency: USD
```
**Result**: Expo halls and dates, Las Vegas January weather, EUR to USD exchange, Vegas tipping customs.

## 🔧 Technical Details

### API Configuration
- **Model**: `gemini-2.0-flash-exp`
- **Temperature**: 0.7 (balanced creativity)
- **Max Tokens**: 2048
- **Grounding**: Google Search enabled

### Response Format
The agent uses structured JSON output:
```json
{
  "reportTitle": "Travel Intelligence Report: [Event] in [Location]",
  "eventSummary": "...",
  "weatherForecast": "...",
  "financialContext": "..."
}
```

### Error Handling
- ❌ Invalid API key → Clear error message
- ❌ Missing fields → Form validation
- ❌ API failure → Detailed error display
- ❌ No event found → Graceful fallback

## 🎨 Design Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Tailwind CSS**: Modern, clean UI
- **Card Layout**: Information organized in digestible cards
- **Color Coding**: Each tool has its own color scheme
- **Loading States**: Spinner with informative messages
- **Smooth Animations**: Fade-in effects for results
- **Accessible**: Semantic HTML and ARIA labels

## ⚠️ Important Notes

### About Simulated Tools
- **Weather, Currency, and Local Context** data is generated by the LLM based on general knowledge
- For production use, replace with real API integrations:
  - Weather: OpenWeatherMap, WeatherAPI
  - Currency: ExchangeRate-API, Fixer.io
  - Local Context: Custom database or API

### API Key Security
- ⚠️ The API key is stored in browser memory only (not persistent)
- ⚠️ For production, move API calls to a backend server
- ⚠️ Never commit your API key to version control
- ⚠️ Consider using environment variables or secret management

### Rate Limits
- Google AI Studio free tier: 60 requests/minute
- For high-volume use, consider paid tier
- Implement caching to reduce API calls

## 🚀 Deployment Options

### Option 1: Local File (Current)
- Simply open `index.html` in a browser
- No server needed
- Perfect for personal use

### Option 2: Static Hosting
- Upload to GitHub Pages, Netlify, or Vercel
- Free hosting with custom domain
- HTTPS by default

### Option 3: Production Server
- Add backend API proxy
- Secure API key storage
- Add user authentication
- Implement caching

## 📈 Future Enhancements

Potential improvements for production:

1. **Real API Integrations**
   - OpenWeatherMap for actual weather
   - ExchangeRate-API for live currency rates
   - Custom local insights database

2. **User Features**
   - Save favorite events
   - Export reports as PDF
   - Email report summaries
   - Compare multiple events

3. **Advanced Intelligence**
   - Flight price tracking
   - Hotel recommendations
   - Restaurant suggestions
   - Itinerary builder

4. **Multi-Language Support**
   - Translate reports
   - Local language phrases
   - Cultural notes

## 🐛 Troubleshooting

### Issue: "API Error: 400"
**Solution**: Check your API key is correct and has Google Search grounding enabled.

### Issue: "No response generated"
**Solution**: Try a more specific event name with year (e.g., "Web Summit 2025" not just "Web Summit").

### Issue: "Failed to parse JSON"
**Solution**: The LLM didn't return structured data. Try again or simplify the event name.

### Issue: No citations showing
**Solution**: Google Search found no relevant sources. Try a more popular/upcoming event.

## 📞 Support

For issues or questions:
- Check the console (F12) for detailed error messages
- Verify your API key at [Google AI Studio](https://makersuite.google.com/app/apikey)
- Ensure you have internet connectivity
- Try a different browser

## 📄 License

MIT License - Feel free to modify and use for your projects!

---

**Built with**: Gemini 2.5 Flash, Tailwind CSS, Vanilla JavaScript
**Purpose**: Demonstration of multi-tool AI agent architecture
**Status**: Production-ready single-page application

