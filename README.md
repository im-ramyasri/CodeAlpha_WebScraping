# 📚 CodeAlpha Web Scraping Project

## 📌 Project Title

**Web Scraping and Dataset Creation from Books to Scrape**

## 🎯 Objective

The objective of this project is to extract book information from a public website using Python-based web scraping techniques. The project demonstrates how to send HTTP requests, parse HTML documents, navigate through multiple web pages, and create a custom dataset for data analysis.

## 🛠️ Technologies Used

* Python 3
* Requests
* BeautifulSoup (bs4)
* Pandas
* HTML Parser (lxml/html.parser)

## 🌐 Website Used

https://books.toscrape.com/

## 📊 Data Extracted

The scraper collects the following information for each book:

* Book Title
* Price
* Rating
* Availability Status
* Product URL

## ⚙️ Project Workflow

1. Send an HTTP request to the website.
2. Retrieve the HTML content of the webpage.
3. Parse the HTML using BeautifulSoup.
4. Identify HTML elements containing book information.
5. Extract required fields:

   * Title
   * Price
   * Rating
   * Availability
   * Product Link
6. Automatically navigate through all pages using pagination.
7. Store the extracted information in a Pandas DataFrame.
8. Export the dataset to a CSV file.

## 🧩 Features

✅ Extracts data from a public website

✅ Handles HTML structure and parsing

✅ Navigates through multiple pages automatically

✅ Creates a structured dataset for analysis

✅ Demonstrates real-world web scraping techniques

✅ Generates a CSV file containing approximately 1000 books

## 📁 Project Structure

CodeAlpha_WebScraping/
│
├── scraper.py
├── books_dataset.csv
├── requirements.txt
├── README.md
└── screenshots/

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/im-ramyasri/CodeAlpha_WebScraping.git
cd CodeAlpha_WebScraping
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

**Windows**

```bash
.\.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Project

```bash
python scraper.py
```

## 📄 Output

The program generates:

**books_dataset.csv**

The dataset contains information for approximately 1000 books collected from multiple pages of the website.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

* Web Scraping using Python
* Sending HTTP Requests
* HTML Parsing and DOM Navigation
* Extracting and Cleaning Data
* Handling Pagination
* Creating Custom Datasets
* Data Storage using CSV and Pandas

## 💡 Future Enhancements

* Export data to Excel and JSON formats
* Add exception handling and logging
* Schedule automatic scraping tasks
* Perform exploratory data analysis and visualizations
* Store scraped data in a database

## 👩‍💻 Author

**Ramya Sri Pichuka**

Student of Artificial Intelligence and Data Science

## 🔗 Repository

CodeAlpha_WebScraping
