
import socket
server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
host ="192.168.31.102"
port = 1233
server.bind((host,port))
server.listen(5)
socketclient , address = server.accept()
print("server waiting for message") 
print("got connection",address)
con = True
while con:
   msg = socketclient.recv(1024)
   msg = msg.decode("utf-8")
   print(msg) 
   if (msg == "quit"):
      con = False
      server.close()


# import socket 
# s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# host = "192.168.31.102"
# port = 6000
# s.bind((host,port))
# s.listen(3)
# print("server listening")
# client , addr = s.accept()
# print("got connection",addr)
# while True:
#    msg = client.recv(1024) 
#    msg = msg.decode("utf-8")
#    print(msg)
#    if (msg == "quit"):
#       break
# s.close()
