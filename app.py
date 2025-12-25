import streamlit as st
import json
import os
from src.crawler import PulseCrawler
from src.extractor import infer_modules

st.set_page_config(page_title="Pulse AI Agent")
st.title("Pulse: Module Extraction Agent")

# Input for the documentation URL
url_to_test = st.text_input("Enter Documentation URL", placeholder="https://help.zluri.com/")

if st.button("Extract Modules"):
    if url_to_test:
        with st.spinner("Step 1: Crawling... Step 2: AI Analyzing..."):
            # 1. Initialize and run crawler
            crawler = PulseCrawler(url_to_test)
            crawler.crawl(url_to_test)
            
            # 2. Get the clean text from crawled pages [cite: 191, 194]
            all_text = crawler.get_text()
            
            if not all_text:
                st.error("Could not extract content from the URL. Please check the link.")
            else:
                # 3. Use Gemini to infer the hierarchy [cite: 198, 199]
                # FIX: We use 'all_text' to match the variable defined above
                result = infer_modules(all_text)
                
                # 4. Display result in UI [cite: 237]
                st.subheader("Extracted Product Hierarchy")
                st.json(result) 
                
                # 5. Save to the 'output' folder for your submission [cite: 40, 240]
                if not os.path.exists('output'): 
                    os.makedirs('output')
                
                with open("output/report.json", "w") as f:
                    # FIX: Removed .dict() because Gemini returns a raw dictionary
                    json.dump(result, f, indent=4)
                
                st.success("Report saved to output/report.json")