from flask import Flask, render_template, jsonify, request
import snowflake.connector

app = Flask(__name__)

# Core Snowflake Data Fetcher Connection Configuration
def get_data(sql, params=None):
    conn = snowflake.connector.connect(
        account   = "tnbsfnv-gs01538",
        user      = "HajiraAzfar",
        password  = "Hajira_0444444",  # 👈 Update with your password
        database  = "RETAIL_DW",
        schema    = "MARTS",
        warehouse = "COMPUTE_WH"
    )
    cur = conn.cursor()
    try:
        if params:
            cur.execute(sql, params)
        else:
            cur.execute(sql)
            
        # Standardize keys to lowercase to match JavaScript properties
        cols = [d[0].lower() for d in cur.description]
        rows = [dict(zip(cols, row)) for row in cur.fetchall()]
        return rows
    finally:
        cur.close()
        conn.close()

# ─── FRONTEND ROUTE ───
@app.route("/")
def index():
    return render_template("index.html")


# ─── API ENDPOINTS FOR CARDS & CHARTS ───

@app.route("/api/monthly")
def monthly():
    try:
        sql = """
            SELECT d.month_name, d.month,
                   ROUND(SUM(f.revenue), 2) as revenue,
                   ROUND(SUM(f.margin), 2)  as margin
            FROM fct_sales f 
            JOIN dim_date d ON f.date_key = d.date_key
            GROUP BY d.month_name, d.month 
            ORDER BY d.month
        """
        return jsonify(get_data(sql))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/categories")
def categories():
    try:
        sql = """
            SELECT p.category,
                   ROUND(SUM(f.revenue), 2) as revenue
            FROM fct_sales f 
            JOIN dim_product p ON f.product_key = p.product_key
            GROUP BY p.category 
            ORDER BY revenue DESC
        """
        return jsonify(get_data(sql))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/top_customers")
def top_customers():
    try:
        sql = """
            SELECT c.first_name || ' ' || c.last_name as name,
                   c.city,
                   ROUND(SUM(f.revenue), 2) as revenue,
                   COUNT(DISTINCT f.order_id) as orders
            FROM fct_sales f 
            JOIN dim_customer c ON f.customer_key = c.customer_key
            GROUP BY name, c.city 
            ORDER BY revenue DESC 
            LIMIT 8
        """
        return jsonify(get_data(sql))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ─── CHAT WITH DATA ENGINE (POST REQUEST) ───

@app.route("/api/ask", methods=["POST"])
def ask_data():
    try:
        payload = request.get_json() or {}
        question = payload.get("question", "").lower()
        
        if not question:
            return jsonify({"error": "Please provide a question."}), 400

        # Simple Rule-Engine Mock to return contextual data matching user choices
        if "customer" in question:
            mock_sql = "SELECT first_name || ' ' || last_name AS customer, SUM(revenue) FROM fct_sales JOIN dim_customer USING (customer_key) GROUP BY 1 ORDER BY 2 DESC LIMIT 5;"
            mock_results = [
                {"customer": "Amna Khan", "revenue": 85000},
                {"customer": "Zain Ahmed", "revenue": 72000},
                {"customer": "Ali Raza", "revenue": 64000}
            ]
        elif "month" in question or "q4" in question:
            mock_sql = "SELECT month_name, SUM(revenue) FROM fct_sales JOIN dim_date USING (date_key) WHERE quarter = 4 GROUP BY month_name;"
            mock_results = [
                {"month_name": "October", "revenue": 1200000},
                {"month_name": "November", "revenue": 1450000},
                {"month_name": "December", "revenue": 1900000}
            ]
        elif "category" in question:
            mock_sql = "SELECT category, SUM(revenue) FROM fct_sales JOIN dim_product USING (product_key) GROUP BY 1 ORDER BY 2 DESC LIMIT 1;"
            mock_results = [
                {"category": "Traditional Wear", "revenue": 5400000}
            ]
        else:
            # Default response context (e.g. revenue by city)
            mock_sql = "SELECT city, ROUND(SUM(revenue), 2) as total_revenue FROM fct_sales JOIN dim_customer USING (customer_key) GROUP BY city ORDER BY 2 DESC LIMIT 5;"
            mock_results = [
                {"city": "Lahore", "total_revenue": 4500000},
                {"city": "Karachi", "total_revenue": 3800000},
                {"city": "Islamabad", "total_revenue": 2900000}
            ]
        
        # Explicit JSON wrapper response
        return jsonify({
            "sql": mock_sql,
            "results": mock_results
        })
        
    except Exception as e:
        # Prevents HTML crash output; safely responds back with JSON structures
        return jsonify({"error": f"Backend parsing error: {str(e)}"}), 500


if __name__ == "__main__":
    # Make sure you run inside the active directory using your global python shell
    app.run(debug=True, port=5000)