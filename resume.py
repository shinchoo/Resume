import streamlit as st
from PIL import Image

with open("style.css") as f:
    st.markdown('<style>{}</style>'.format(f.read()), unsafe_allow_html=True)

#####################
# Header 
st.write('''
# Shin H. Choo
##### *Resume* 
''')

image = Image.open('증명사진.jpg')
st.image(image, width = 150)

st.markdown('## Summary', unsafe_allow_html=True)
st.info('''
- Data Scientist and Buyer with 4+ years of experience developing and deploying ML solutions for manufacturing, logistics, and analytics.
- Skilled in end-to-end delivery (anomaly detection, optimization, forecasting) with a proven record of implementing scalable, cost-saving analytics in production
        ''')

#####################
# Navigation

st.markdown('<link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.0.0/css/bootstrap.min.css" integrity="sha384-Gn5384xqQ1aoWXA+058RXPxPg6fy4IWvTNh0E263XmFcJlSAwiGgFAW/dAiS6JXm" crossorigin="anonymous">', unsafe_allow_html=True)

st.markdown("""
<nav class="navbar fixed-top navbar-expand-lg navbar-dark" style="background-color: #16A2CB;">
  <a class="navbar-brand" href="https://shinchoo.github.io/" target="_blank">Shin H. Choo</a>
  <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
    <span class="navbar-toggler-icon"></span>
  </button>
  <div class="collapse navbar-collapse" id="navbarNav">
    <ul class="navbar-nav">
      <li class="nav-item active">
        <a class="nav-link disabled" href="/">Home <span class="sr-only">(current)</span></a>
      </li>
      <li class="nav-item">
        <a class="nav-link" href="#education">Education</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" href="#work-experience">Work Experience</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" href="#academic-projects">Freelance Projects</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" href="#academic-projects">Academic Projects</a>
      </li>
      <li class="nav-item">
        <a class="nav-link" href="#social-media">Social Media</a>
      </li>
    </ul>
  </div>
</nav>
""", unsafe_allow_html=True)

#####################
# Custom function for printing text
def txt(a, b):
    col1, col2 = st.columns([4,1])
    with col1:
        st.markdown(a)
    with col2:
        st.markdown(b)

def txt2(a,b):
    col1, col2 = st.columns([1,4])
    with col1:
        st.markdown(f'`{a}`')
    with col2:
        st.markdown(b)

def txt3(a,b):
    col1, col2 = st.columns([1,2])
    with col1:
        st.markdown(a)
    with col2:
        st.markdown(b)

#####################
st.markdown('''
## Education
''')

txt('**Master of Applied Data Science**, *University of Michigan - Ann Arbor*',
    '2023-2025')

txt('**Bachelors of Science** (Economics, Statistics Minor), *University of Michigan - Ann Arbor*',
    '2019-2022')

#####################
st.markdown('''
## Work Experience
''')

txt('**Data Scientist & Buyer**, General Motors',
    '2025-Present')
st.markdown('''
- Developed an air-freight invoice anomaly detection system, rebuilding contract rate logic in a SQL-to-Python pipeline that reprices $41M in billing (three-segment min-max caps, dimensional-weight conversion, FX normalization) to produce an auditable actual-vs-contract residual on every invoice 
- Engineered 27 features (contract-deviation residuals, cost-per-kg spreads, lane-normalized accessorial mix, rare-code and duplicate flags) and deployed a scikit-learn Isolation Forest that screens the full invoice population instead of a sample, surfacing overbilling that sample-based audit missed and recovering ~$230K to date 
- Designed a closed-loop audit workflow (Power Automate, SharePoint, Delta tables) that routes a weekly model-ranked queue to the external audit team, writes confirmed recoveries back as training labels, and embeds randomized control slots to measure model lift against random selection 
- Built a market-adjusted benchmarking framework for inbound international air freight, matching contract rates on 8 strategic lanes into the U.S. (e.g., ICN–ORD, PVG–ORD) to IATA CargoIS lane-level indices; re-bid lanes priced 15% below market vs. a ~10% historical renewal baseline (5 pp improvement), about $700K in cost avoidance 
- Productionized the pipeline on Azure Databricks with CI/CD (GitHub Actions, Databricks Asset Bundles, pytest), isolated dev/prod environments, service-principal jobs, and idempotent Delta tables, replacing a laptop-dependent weekly process with an automated, team-owned system 
- Built a Streamlit decision-support app for transportation change requests (route visualization, market benchmarking, APV impact forecasting through contract expiration) and Power BI dashboards tracking invoice-level spend and contract leakage against contracted APV 
- Quantified the causal cost of the 2026 Hormuz disruption on inbound air freight with an event-study DiD (Gulf-routing exposure as dose)       
''')

txt('**Data Scientist/Analytics**, KLA Corporation',
    '2022-2025')
st.markdown('''
- Developed and deployed a logistic regression classifier (Python, Snowflake SQL) that corrected 5M+ misclassified product part records at 95% accuracy, generating $1.2M+ in annual savings and a 30% operational efficiency gain 
- Ran A/B tests comparing manufacturing tool-waiver groups, using t-tests for mean differences and two-sample Kolmogorov–Smirnov tests for distribution shifts (SciPy, SQL), producing data-driven recommendations that improved non-conformance metrics by $1.2M+ per year 
- Built ETL pipelines (Python, Spark, SQL) unifying ENOVIA, SAP, and Snowflake data to automate BOM reporting, cutting Engineering Change Order cycle time by 50% 
- Automated daily DHL shipment ingestion via SFTP into Snowflake (pysftp, Snowflake connector), reducing processing time by 84% for 100+ business and analytics stakeholders 
- Delivered 15+ Power BI dashboards on Python and Power Query data flows, achieving a 50% efficiency gain across 10 business units            
''')

txt('**Data Analyst Intern**, Quicken Loans (Rocket Mortgage)',
    '2021-2021')
st.markdown('''
- Built an XGBoost time-series forecasting model with U.S. Bureau of Labor Statistics indicators (via API) to predict loan approval rates and monthly authorization volumes 
- Developed a Power BI dashboard on automated Python-SQL ETL tracking daily production KPIs and forbearance trends for leadership decisions on $30M+ in daily revenue 
''')

txt('**Sergeant/Squad Leader**, U.S. Army (Active Duty)',
    '2015-2019')
st.markdown('''
- Managed budgeting and cost estimation for logistics, equipment, and personnel across 7 major training programs using Excel-based quantitative planning models 
- Automated personnel and financial reporting across 8 units with Excel VBA, cutting manual workload by 70%; led and mentored a team of 8 soldiers 
''')

#####################
st.markdown('''
## Academic Projects
''')

txt('**2020 COVID-19 Forecasting**',
    'Regression')
st.markdown('''
- Developed end-to-end time series forecasting pipeline in Python (statsmodels, pandas) to predict daily new COVID-19 cases across six countries, utilizing ARIMA and VAR models; delivered forecasts and cross-country trends to inform public health policy and resource planning
''')

txt('**IMDB Movie Recommender System**',
    '(Un)Supervised')
st.markdown('''
- Developed a movie sentiment classifier achieveing 69.4% accuracy and 0.67 F1 by engineering BERT plot feature and training ensemble models (XGBoost, Random Forecast, Logistic Regression) with hyperparamete optimization in Python
- Clustered movies by themes, raising sillhouette score to 0.46 by applying TF-IDF, KMeans, and UMAP - revealing genre-driven structures within the dataset
''')
#####################
st.markdown('''
## Freelance Projects
''')

txt('**OneCoffee.io**',
   'Full-Stack Marketing & CRM Web Application')
st.markdown('''
- Designed and deployed a production marketing website and password-protected admin CRM (Supabase / PostgreSQL, Google Apps Script), syncing inquiry status from public forms to admin views through database triggers without a dedicated server
''')
#####################
st.markdown('''
## Skills
''')
txt3('Programming', '`Python`, `R`')
txt3('Data processing/wrangling', '`SQL`, `pandas`, `numpy`')
txt3('Data visualization', '`matplotlib`, `seaborn`, `plotly`, `altair`, `ggplot2`')
txt3('Machine Learning', '`scikit-learn`')
txt3('Deep Learning', '`TensorFlow`')
txt3('Model deployment', '`streamlit`')
txt3('Methods','`Linear/Logistic Regression`,`Random Forest`,`SVM`,`KNN`,`Gradient Boosting Machine`,`Time-Series Forecasting`,`K-Means Clustering`,`Principal Component Analysis`,`t-SNE`,`Large Language Models`,`Natural Language Proessing`')

#####################
st.markdown('''
## Social Media
''')
txt2('LinkedIn','https://www.linkedin.com/in/shin-choo-3b87b41ab/')
txt2('GitHub','https://shinchoo.github.io/')
