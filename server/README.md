## Client - Server communication.

Real time communication between the client and server is achived through the use of a websockets. This feature allows for bi-directional communcation using the emit() function.
See constants.py for a list of event codes.
Usage:

***Server***
```
socket.emit('<event_name>', <data>)
```

***Client***
```
socket.on('<event_name>', (data) => {
      // Do something...
});
```