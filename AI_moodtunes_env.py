import gym
from gym import spaces
import numpy as np
import random


class MoodTunesEnv(gym.Env):
    """
    Custom Environment for Mood-Based Music Recommendation
    ----------------------------------------------
    State = [user_mood, last_song_valence, last_song_energy, last_song_tempo]
    Action = index of a song to recommend (0 to num_songs-1)
    Reward = based on simulated user feedback
    """

    def __init__(self, num_songs=100):
        super(MoodTunesEnv, self).__init__()

        self.num_songs = num_songs

        # --- SONG DATABASE (simulated features) ---
        # Each song has valence, energy, tempo (normalized 0-1)
        self.song_features = np.random.rand(num_songs, 3)

        # --- STATE SPACE ---
        # 1 mood value + 3 features of last played song = 4 values
        self.observation_space = spaces.Box(
            low=0.0, high=1.0, shape=(4,), dtype=np.float32
        )

        # --- ACTION SPACE ---
        # Choose a song index
        self.action_space = spaces.Discrete(num_songs)

        # --- Initialize mood & state ---
        self.user_mood = None
        self.state = None


    # -----------------------------------------------------
    # RESET: Called at the beginning of each episode
    # -----------------------------------------------------
    def reset(self):
        # Mood in [0,1]: 0 = sad, 1 = happy
        self.user_mood = np.random.rand()

        # Dummy last song (all zeros initially)
        last_song_features = np.zeros(3)

        # Construct state
        self.state = np.append(self.user_mood, last_song_features)

        return self.state, {}


    # -----------------------------------------------------
    # STEP: Agent selects an action and environment responds
    # -----------------------------------------------------
    def step(self, action):

        # Extract selected song features
        song_valence, song_energy, song_tempo = self.song_features[action]

        # ------------ REWARD FUNCTION ---------------
        # Reward based on how close song valence is to the user's mood
        mood_match = 1 - abs(self.user_mood - song_valence)

        # Add small randomness to simulate real behavior
        mood_match += np.random.normal(0, 0.05)

        # Clamp reward
        reward = np.clip(mood_match, -1, 1)

        # ---------------- UPDATE STATE ----------------
        self.state = np.array([
            self.user_mood,
            song_valence,
            song_energy,
            song_tempo
        ])

        # Episode length is fixed or end randomly
        done = False

        return self.state, reward, done, False, {}


    # -----------------------------------------------------
    # For rendering (optional)
    # -----------------------------------------------------
    def render(self):
        print(f"Mood: {self.user_mood:.2f}, State: {self.state}")



from stable_baselines3 import DQN

env = MoodTunesEnv(num_songs=200)

model = DQN("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=100000)

model.save("moodtunes_dqn")

