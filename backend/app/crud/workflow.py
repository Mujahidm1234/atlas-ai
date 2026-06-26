from sqlalchemy.orm import Session

from app.models.workflow import Workflow
from app.schemas.workflow import WorkflowCreate


def create_workflow(
    db: Session,
    workflow: WorkflowCreate,
    owner_id: int,
):
    db_workflow = Workflow(
        name=workflow.name,
        description=workflow.description,
        owner_id=owner_id,
    )

    db.add(db_workflow)
    db.commit()
    db.refresh(db_workflow)

    return db_workflow


def get_workflows(
    db: Session,
    owner_id: int,
):
    return (
        db.query(Workflow)
        .filter(Workflow.owner_id == owner_id)
        .all()
    )

def get_workflow(
    db: Session,
    workflow_id: int,
    owner_id: int,
):
    return (
        db.query(Workflow)
        .filter(
            Workflow.id == workflow_id,
            Workflow.owner_id == owner_id,
        )
        .first()
    )


def update_workflow(
    db: Session,
    db_workflow: Workflow,
    workflow: WorkflowCreate,
):
    db_workflow.name = workflow.name
    db_workflow.description = workflow.description

    db.commit()
    db.refresh(db_workflow)

    return db_workflow


def delete_workflow(
    db: Session,
    db_workflow: Workflow,
):
    db.delete(db_workflow)
    db.commit()