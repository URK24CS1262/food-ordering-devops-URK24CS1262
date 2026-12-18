from service_factory import create_service_app
app=create_service_app("users","User Service",5001,['name', 'email'],[])
if __name__=="__main__": app.run(host="0.0.0.0",port=5001,debug=False)
