import socket
s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host = socket.gethostname()
port = 1234
s.bind((host,port))
s.listen(5)
socketclient,addr = s.accept()
print("got connection ",addr)
con = True
while con :
   msg = socketclient.recv(1024)
   msg = msg.decode("utf-8")
   print(msg)
   if (msg == "quit"):
      con = False
   reply = input("server reply :")
   socketclient.send(reply.encode("utf-8"))
   if reply == "quit":
      break

socketclient.close()
s.close()
print("connection closed")


 