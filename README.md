Steps to run this repo (if running from unzipped folder):

1. `python3 -m venv .venv` - Build a virtual environment
2. `source .venv/bin/activate` - Activate the virtual environment
3. `pip install -r requirements.txt` - Installed required packages
4. Run `basic_analysis.ipynb` to check basic analyses
5. Run `viz_time_facility_priority.ipynb` and `viz_trends.ipynb` to check relevant plots

Steps to run this repo (if cloned from Github):

1. `mkdir ./input`
2. Copy `FACILITIES.csv`, `FULFILLMENT.csv`, and `PRODUCTS.csv` to `./input/`
3. `python3 -m venv .venv` - Build a virtual environment
4. `source .venv/bin/activate` - Activate the virtual environment
5. `pip install -r requirements.txt` - Installed required packages
6. Must run `data_cleansing.ipynb` before anything else
7. Run `basic_analysis.ipynb` to check basic analysis
8. Run `viz_time_facility_priority.ipynb` and `viz_trends.ipynb` to check relevant plots