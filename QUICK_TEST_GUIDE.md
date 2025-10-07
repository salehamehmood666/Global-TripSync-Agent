# Quick Test Guide - Global Event & Resource Tracker

## 🚀 Testing Your Agent (Step-by-Step)

### Step 1: Get Your Gemini API Key (Free)

1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the API key

### Step 2: Test with Sample Data

Use these sample inputs to test the agent:

#### Test Case 1: Tech Conference 🖥️
```
Event Name: Web Summit 2025
Location: Lisbon, Portugal
Budget Currency: USD
Target Currency: EUR
API Key: [Your Gemini API Key]
```

#### Test Case 2: Music Festival 🎵
```
Event Name: Coachella 2025
Location: Indio, California, USA
Budget Currency: GBP
Target Currency: USD
API Key: [Your Gemini API Key]
```

#### Test Case 3: Trade Show 📊
```
Event Name: CES 2025
Location: Las Vegas, USA
Budget Currency: EUR
Target Currency: USD
API Key: [Your Gemini API Key]
```

#### Test Case 4: Sports Event ⚽
```
Event Name: FIFA World Cup 2026
Location: New York, USA
Budget Currency: CAD
Target Currency: USD
API Key: [Your Gemini API Key]
```

### Step 3: Review the Results

After clicking "Generate Travel Intelligence Report", you should see:

✅ **Report Title** - Custom title for your event
✅ **Event Summary Card** (Green badge: Google Search) - Real event details
✅ **Weather Forecast Card** (Blue badge: Weather API) - Expected weather
✅ **Financial Context Card** (Green + Yellow badges) - Exchange rates + local tips
✅ **Citations** - Real source links from Google Search

### Expected Response Time
- ⏱️ **5-10 seconds** for complete analysis
- Shows loading spinner with progress message

### What to Look For

1. **Event Summary** should have:
   - Specific dates
   - Venue name/address
   - Key highlights
   - Ticket information

2. **Weather Forecast** should have:
   - Temperature ranges
   - Weather conditions
   - Packing suggestions
   - Seasonal tips

3. **Financial Context** should have:
   - Exchange rate (your currency → local currency)
   - Budget estimates (accommodation, food, transport)
   - Tipping customs
   - Payment methods
   - Local requirements

4. **Citations** should show:
   - Real website URLs
   - Clickable links
   - Source titles

### Common Issues & Solutions

❌ **Error: "Invalid API Key"**
- Solution: Double-check your API key from Google AI Studio

❌ **Error: "No response generated"**
- Solution: Try a more specific event name with year

❌ **Error: "Failed to parse JSON"**
- Solution: Try again - sometimes the LLM needs a retry

❌ **No citations showing**
- Solution: Event might be too generic - try popular upcoming events

### Testing Checklist

- [ ] Browser opens successfully
- [ ] Form displays with all 5 input fields
- [ ] API key input is password-masked
- [ ] Submit button is clickable
- [ ] Loading spinner appears when submitted
- [ ] Results appear in ~5-10 seconds
- [ ] All 4 cards display with data
- [ ] Citations show real URLs
- [ ] Links are clickable and open in new tab
- [ ] Design is responsive (try resizing browser)
- [ ] No console errors (F12 → Console)

### Browser Console Test

Press **F12** to open Developer Tools and check:

1. **Console Tab**: Should have no red errors
2. **Network Tab**: Should show successful API call to `generativelanguage.googleapis.com`
3. **Response**: Should contain JSON with all required fields

### Performance Test

- ✅ Initial load: Instant (single HTML file)
- ✅ API response: 5-10 seconds
- ✅ UI rendering: Instant after API response
- ✅ Mobile responsive: Yes
- ✅ Works offline: No (requires API)

### Example Success Output

```
Report Title: 
"Travel Intelligence Report: Web Summit 2025 in Lisbon, Portugal"

Event Summary:
"Web Summit 2025 is scheduled to take place from November 10-13, 2025 
at the Altice Arena in Lisbon, Portugal. As one of the world's largest 
technology conferences..."

Weather Forecast:
"Lisbon in mid-November typically experiences mild autumn weather with 
temperatures ranging from 12-18°C (54-64°F)..."

Financial Context:
"Current exchange rate: 1 USD ≈ 0.92 EUR. Budget estimates for Web Summit 
attendees: €80-120 per night for mid-range hotels..."

Citations:
[1] Web Summit Official Website - https://websummit.com
[2] Lisbon Tourism Board - https://...
```

### Next Steps After Testing

1. ✅ **Share**: Send the HTML file to others
2. ✅ **Deploy**: Upload to GitHub Pages or Netlify
3. ✅ **Customize**: Modify colors, add more tools
4. ✅ **Integrate**: Add real Weather/Currency APIs
5. ✅ **Extend**: Add PDF export, save history, etc.

---

**Happy Testing! 🚀**

If everything works, you're ready to deploy or present this agent!

