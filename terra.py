import subprocess

def terraform_run(command):
    process = subprocess.run(command, shell=True, check= True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(process.stdout.decode())

directory = "H:\python-workshop\terra-automate\Wanderlust-Mega-Project\terraform"


terra_init_cmd = f"terraform -chdir={directory} init"
terra_plan_cmd = f"terraform -chdir={directory} plan"
terra_apply_cmd = f"terraform -chdir={directory} apply -auto-approve"
terra_destroy_cmd = f"terraform -chdir={directory} destroy -auto-approve"

terraform_run(terra_init_cmd)