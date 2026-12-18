from service_factory import create_service_app
app=create_service_app("restaurants","Restaurant Service",5002,['name'],[{'name': 'Campus Cafe', 'location': 'Karunya Campus'}, {'name': 'Spice Garden', 'location': 'Coimbatore'}, {'name': 'Green Bowl', 'location': 'Coimbatore'}])
if __name__=="__main__": app.run(host="0.0.0.0",port=5002,debug=False)
