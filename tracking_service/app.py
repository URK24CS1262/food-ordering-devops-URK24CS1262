from service_factory import create_service_app
app=create_service_app("tracking_updates","Tracking Service",5007,['order_id', 'status'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5007,debug=False)
