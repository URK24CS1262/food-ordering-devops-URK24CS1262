from service_factory import create_service_app
app=create_service_app("menu_items","Menu Service",5003,['restaurant_id', 'name', 'price'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5003,debug=False)
