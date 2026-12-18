import os, requests
from flask import Flask, jsonify, request, Response
app=Flask(__name__)
URLS={
"users":os.getenv("USER_SERVICE_URL","http://127.0.0.1:5001"),
"restaurants":os.getenv("RESTAURANT_SERVICE_URL","http://127.0.0.1:5002"),
"menu":os.getenv("MENU_SERVICE_URL","http://127.0.0.1:5003"),
"cart":os.getenv("CART_SERVICE_URL","http://127.0.0.1:5004"),
"orders":os.getenv("ORDER_SERVICE_URL","http://127.0.0.1:5005"),
"payments":os.getenv("PAYMENT_SERVICE_URL","http://127.0.0.1:5006"),
"tracking":os.getenv("TRACKING_SERVICE_URL","http://127.0.0.1:5007"),
"deliveries":os.getenv("DELIVERY_SERVICE_URL","http://127.0.0.1:5008")}
@app.get("/")
def home(): return jsonify({"application":"Online Food Ordering API Gateway","status":"running","routes":list(URLS)})
@app.get("/health")
def health(): return jsonify({"service":"API Gateway","status":"healthy"})
@app.route("/api/<service>",defaults={"subpath":""},methods=["GET","POST","PUT","PATCH","DELETE"])
@app.route("/api/<service>/<path:subpath>",methods=["GET","POST","PUT","PATCH","DELETE"])
def forward(service,subpath):
    if service not in URLS: return jsonify({"error":"Unknown service","available":list(URLS)}),404
    try:
        r=requests.request(request.method,URLS[service].rstrip("/")+"/"+subpath,params=request.args,data=request.get_data(),headers={"Content-Type":request.headers.get("Content-Type","application/json")},timeout=25)
        return Response(r.content,status=r.status_code,content_type=r.headers.get("Content-Type","application/json"))
    except requests.RequestException as e:
        return jsonify({"error":"Microservice unavailable","service":service,"details":str(e)}),502
if __name__=="__main__": app.run(host="0.0.0.0",port=int(os.getenv("PORT","5000")))
