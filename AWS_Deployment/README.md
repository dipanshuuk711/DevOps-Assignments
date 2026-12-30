# AWS Deployment

This assignment deploys the Express frontend and Flask backend from [Docker with Node and Flask](../Docker_with_Node_and_Flask/) in three AWS configurations. The walkthrough, terminal output, and browser screenshots are in [AWS_Dipanshu.pdf](AWS_Dipanshu.pdf). The architecture is summarized in [deployment-overview.png](deployment-overview.png).

## Deployment approaches

### 1. Both services on one EC2 instance

- Amazon Linux 2023 EC2 host runs Nginx, the Express frontend, and the Flask backend.
- Nginx accepts public HTTP traffic on port `80` and routes it to Express on port `3000`.
- Express calls Flask locally on port `8000`.
- Flask stores submitted form data in MongoDB Atlas.

### 2. Frontend and backend on separate EC2 instances

- The frontend instance runs Nginx and Express; the backend instance runs Flask on port `8000`.
- Express calls Flask through the instances' private network addresses.
- The backend security group allows port `8000` from the frontend security group.
- Flask continues to use MongoDB Atlas.

### 3. Containerized services with ECR and ECS

- The frontend and backend are built as separate Docker images and pushed to private Amazon ECR repositories.
- Separate ECS services run the Express frontend and Flask backend using ECS Express Mode in the default VPC.
- ECS provides HTTPS load balancers and service networking; the backend connects to MongoDB Atlas.

## Recorded endpoints

The PDF records the ECS Express Mode endpoints below:

- Frontend: <https://ex-649f722691314135a0bf49047dc2c8dd.ecs.ap-south-1.on.aws/>
- Backend greeting: <https://fl-60d2a52ec5ec4c619ebf3a61e8c05461.ecs.ap-south-1.on.aws/>
- Backend API: <https://fl-60d2a52ec5ec4c619ebf3a61e8c05461.ecs.ap-south-1.on.aws/api>

The assignment also includes EC2 public IPs from earlier runs. Those addresses may change after an instance is stopped and started, so use the current instance public IP for an EC2 deployment.

## Source application

The deployed application repository is [Docker-with-node-and-python](https://github.com/dipanshuuk711/Docker-with-node-and-python). It contains the Express frontend, Flask API, and container definitions used for the ECS deployment.
