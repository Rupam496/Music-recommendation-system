from stable_baselines3 import DQN

env = MoodTunesEnv(num_songs=200)

model = DQN("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=100000)

model.save("moodtunes_dqn")

