import boto3
import requests
import os

SLACK_WEBHOOK_URL = os.environ['SLACK_WEBHOOK_URL']

def lambda_handler(event, context):
    ec2 = boto3.resource('ec2')
    unused_volumes = []
    total_savings = 0

    for volume in ec2.volumes.all():
        if volume.state == "available":  # "available" means unattached
            unused_volumes.append(volume.id)
            total_savings += (volume.size * 0.10)  # Rough estimate: $0.10 per GB

    if unused_volumes:
        message = {
            "text": f"🚀 *FinOps Alert:* Found {len(unused_volumes)} unattached EBS volumes.\n"
                    f"Potential Monthly Savings: *${total_savings:.2f}*\n"
                    f"IDs: {', '.join(unused_volumes)}"
        }
        requests.post(SLACK_WEBHOOK_URL, json=message)
    
    return {"status": "success", "volumes_found": len(unused_volumes)}
