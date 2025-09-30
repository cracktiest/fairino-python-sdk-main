JOINT_LIMITS = {
    (-174.99, 174.504, 0),     # J1
    # (-264.99, 84.504, -90.25), # J2
    (-140, 21, -90.25), # J2
    (-160.0, 159.71, 0),       # J3
    (-264.99, 84.504, -90.25), # J4
    (-174.99, 174.504, 2),     # J5
    (-174.99, 174.504, 0)      # J6
}

def check_joint_limits(joint_values):

    if len(joint_values) != 6:
        return False, "Error: Must provide 6 joint values."

    for i, (val, (min_val, max_val, _)) in enumerate(zip(joint_values, JOINT_LIMITS), start=1):
        if not (min_val <= val <= max_val):
            return False, f"Joint J{i} out of range! Value={val}, Allowed=({min_val}, {max_val})"

    return True, "All joints are within limits."