import socket
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host = socket.gethostname()
port = 1234
s.connect((host,port))
con = True
while con:
    msg = input("enter msg :")
    s.send(msg.encode("utf-8"))
    reply = s.recv(1024).decode("utf-8")
    print("server",reply)
    if msg == "quit":
      con = False
 
s.close()
