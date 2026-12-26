"""One continuous shot: glide, stop, hold. Each move LANDS as a new voiceover line starts.

C = glide.Glide(START, MOVES, TOTAL); in pose(f): C.apply(cam, f)   (heavy.apply(cam, C, f) also works)
pose : (x, distance, height) or (x, distance, height, subject_y)   subject_y = depth of who we look at (focus)
MOVES: (leave frame, land frame, to pose, via)   via = (x, distance, height) to curve through a window/door, or None
Push in more often than you pull out. Short line (under ~2 s): stay put or nudge in. No cuts: all places in one world.
"""
import math

def ease(u): return u*u*u*(u*(u*6-15)+10)

def full(p): return tuple(p) if len(p) == 4 else tuple(p) + (0.0,)

class Glide:
    def __init__(self, start, moves, total, tilt=1.0):
        self.start, self.total, self.tilt = full(start), total, tilt
        self.moves = [(a, b, full(p), v) for a, b, p, v in moves]

    def pose(self, f):
        here = self.start
        for a, b, to, via in self.moves:
            if f >= b: here = to; continue
            if f > a:
                u = ease((f-a)/(b-a))
                p = [x+(y-x)*u for x, y in zip(here, to)]
                if via: p[:3] = [(1-u)**2*x + 2*u*(1-u)*m + u*u*y for x, m, y in zip(here, via, to)]
                return tuple(p)
            break
        return here

    def state(self, f):
        """-> (x, focus distance, height, roll), as camera.Camera.state"""
        x, d, z, y = self.pose(f)
        return x, d + y, z, 0

    def apply(self, cam, f):
        x, d, z, _ = self.pose(f)
        cam.location = (x, -d, z); cam.rotation_euler = (math.radians(90-self.tilt), 0, 0)
