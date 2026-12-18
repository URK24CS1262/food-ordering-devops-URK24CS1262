from service_factory import create_service_app
app=create_service_app("payments","Payment Service",5006,['order_id', 'amount', 'method'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5006,debug=False)
