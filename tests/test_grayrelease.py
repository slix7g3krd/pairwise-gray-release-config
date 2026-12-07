import pytest
import fullstack.grayrelease as mod

CASES = [
    ("grl_user_bucket", (1,)),
    ("grl_config_version", (1,)),
    ("grl_cache_clear", (1,)),
    ("grl_independent_key", (1,)),
    ("grl_hot_rollback", (1,)),
    ("grl_session_rebuild", (1,)),
    ("load_grayrelease", (1,)),
    ("build_grayrelease", (1,)),
    ("render_grayrelease", (1,)),
    ("validate_grayrelease", (1,)),
    ("metrics_grayrelease", (1,)),
    ("audit_grayrelease", (1,)),
    ("fallback_grayrelease", (1,)),
    ("determinism_grayrelease", (1,)),
    ("replay_grayrelease", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
