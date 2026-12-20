import subprocess

# Deliberate Security Issue: Added Only To Test Security Gate
def run_command(command): subprocess.run(command, shell=True)