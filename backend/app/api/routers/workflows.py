from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, get_db
from app.crud.workflow import create_workflow, get_workflows
from app.schemas.workflow import WorkflowCreate, WorkflowResponse
from fastapi import HTTPException

from app.crud.workflow import (
    create_workflow,
    get_workflows,
    get_workflow,
    update_workflow,
    delete_workflow,
)

router = APIRouter(
    prefix="/workflows",
    tags=["Workflows"],
)


@router.post("", response_model=WorkflowResponse)
def create_new_workflow(
    workflow: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return create_workflow(
        db=db,
        workflow=workflow,
        owner_id=current_user.id,
    )


@router.get("", response_model=list[WorkflowResponse])
def list_workflows(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return get_workflows(
        db=db,
        owner_id=current_user.id,
    )

@router.get("/{workflow_id}", response_model=WorkflowResponse)
def get_single_workflow(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    workflow = get_workflow(
        db=db,
        workflow_id=workflow_id,
        owner_id=current_user.id,
    )

    if not workflow:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found",
        )

    return workflow

@router.put("/{workflow_id}", response_model=WorkflowResponse)
def edit_workflow(
    workflow_id: int,
    workflow: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    db_workflow = get_workflow(
        db=db,
        workflow_id=workflow_id,
        owner_id=current_user.id,
    )

    if not db_workflow:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found",
        )

    return update_workflow(
        db=db,
        db_workflow=db_workflow,
        workflow=workflow,
    )

@router.delete("/{workflow_id}")
def remove_workflow(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    db_workflow = get_workflow(
        db=db,
        workflow_id=workflow_id,
        owner_id=current_user.id,
    )

    if not db_workflow:
        raise HTTPException(
            status_code=404,
            detail="Workflow not found",
        )

    delete_workflow(
        db=db,
        db_workflow=db_workflow,
    )

    return {
        "message": "Workflow deleted successfully"
    }