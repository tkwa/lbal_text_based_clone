General Spec for Video Game Tasks

Two containers, a game container and an agent container
Game container contains game executable and game API mod 
Server on the game container that hooks into inspects background to
 log 
Events,
 intermediate scores to the transcript
replay strings,
 and add any needed functionality to game API. 
Server or API has an endpoint for restarting the game / beginning a new run
Game container and agent container connected by TCP/IP (unix socket doesn’t work with hawk)
Use dvc for storing executables / mod files / large files, will need to set up dvc in containers and pass secrets. 
Agent container contains documentation on how to use the API / server
Agent container contains wiki / resources on game.
Game elements need to be able to be represented to agent via API, such that a human could also play via that API
Game needs to not be real-time
Game needs to have seeded randomness
Don’t use inspect @tool. Just use code in the container (so any agent can use it, including human baseliners)
Track inputs to server for each attempt in a ‘replay string’ so that we can replay the actions of that attempt in the game within a replay viewer. 
Set seed for games with randomness. 
Generate a new seed (deterministically) on each new attempt (using the initial seed), so that new attempts are still different, but each run has same randomness over multiple attempts. 
The current attempt seed should be included in the replay string 
Replay viewer has same container set up as game container but exposes a port for a locally run VNC program to attach (like tigerVNC)
We should be able to provide an initial seed to the game as an inspect-ai task arg that gets passed to the game container via a SAMPLE_METADATA environment variable and we should set the initial seed of the game with it. 
The SAMPLE_METADATA should have a default valid test value so that we can test the docker container separately from having to start via inspect.
Will (sometimes) need to be the linux version of the game. 
