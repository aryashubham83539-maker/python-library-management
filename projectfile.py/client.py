import socket
# server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# host = socket.gethostname()
# port = 1233
# server.connect((host,port))
# msg = "hello this client one"
# server.send(msg.encode("utf-8"))


s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host =  "192.168.31.102"
port =  1233
s.connect((host,port))
while True:
    msg = input("enter msg :")
    s.send(msg.encode("utf-8"))
    if( msg == "quit"):
        break
    s.close()
