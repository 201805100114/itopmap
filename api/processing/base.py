import json
from datetime import datetime
from abc import ABC, abstractmethod


class BaseProcessor(ABC):
    @property
    @abstractmethod
    def stages(self):
        pass

    def update_stage(self, order, stage_index, description=''):
        stage = self.stages[stage_index]
        total = len(self.stages)
        progress = int((stage_index + 1) / total * 100)
        steps = json.loads(order.processing_steps or '[]')
        steps.append({
            'stage': stage,
            'status': 'done',
            'description': description or stage,
            'timestamp': datetime.utcnow().isoformat()
        })
        order.processing_steps = json.dumps(steps, ensure_ascii=False)
        order.processing_stage = stage
        order.processing_progress = progress
        from app import db
        db.session.commit()

    def fail_order(self, order, error_msg):
        order.status = 'submitted'
        order.processing_stage = None
        order.processing_progress = 0
        steps = json.loads(order.processing_steps or '[]')
        steps.append({
            'stage': 'ERROR',
            'status': 'error',
            'description': error_msg,
            'timestamp': datetime.utcnow().isoformat()
        })
        order.processing_steps = json.dumps(steps, ensure_ascii=False)
        from app import db
        db.session.commit()

    @abstractmethod
    def process(self, order):
        pass
