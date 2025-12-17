from flask import Flask

'''
it craeytes an instance of a class,
which will us your wsgi(web sercer gateway interface
)'''

##WSGI APPLICATION
app=Flask(__name__)

@app.route("/")
def wel():
 return "welcome to the flask course this should be amazing corse"



if __name__=="main":
 app.run()
