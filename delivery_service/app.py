from service_factory import create_service_app
app=create_service_app("deliveries","Delivery Service",5008,['order_id', 'partner_name'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5008,debug=False)
