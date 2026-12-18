from service_factory import create_service_app
app=create_service_app("orders","Order Service",5005,['user_id', 'items', 'total'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5005,debug=False)
