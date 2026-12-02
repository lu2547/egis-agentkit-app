"""通过可信部署入口初始化系统专家，并向公司组授予使用权。"""

from egis_agentkit.errors import Conflict, NotFound
from egis_agentkit.service._user import UserService
from egis_agentkit.service.access._grant import GrantService
from egis_agentkit.service.agent._agent_manager import AgentManager
from egis_agentkit.storage.model import AgentDefinition, AgentUpdate, Grant, User


async def provision_company_assistant(
    storage,
    config,
    policies,
    *,
    identifier,
    name,
    display_name,
    payload,
    tools,
    tool_version,
):
    actor = User(user_id="system", username="系统", role_type="admin")
    required = [
        {
            "resource_type": "tool",
            "resource_id": tool.name,
            "resource_version": tool_version,
            "resource_view_type": "system",
        }
        for tool in tools
    ]
    async with storage.definition_write() as write:
        await write.assets.lock_resource("agent", identifier)
        agents = AgentManager(write, policies, config_provider=config)
        try:
            definition = await write.agents.get_definition(identifier)
        except NotFound:
            definition = await agents.add_definition(
                actor,
                AgentDefinition(
                    id=identifier,
                    agent_name=name,
                    agent_display_name=display_name,
                    owner_type="system",
                    owner_id=actor.user_id,
                    payload={**payload, "bindings": required},
                ),
            )
        if (
            definition["owner_type"] != "system"
            or definition["owner_id"] != actor.user_id
            or definition["agent_name"] != name
        ):
            raise Conflict(f"{display_name}的定义身份已被占用")

        bindings = definition["payload"].get("bindings", [])
        required_ids = {ref["resource_id"] for ref in required}
        bound_ids = {
            ref["resource_id"]
            for ref in bindings
            if ref.get("resource_type") == "tool"
            and ref.get("resource_view_type", "system") == "system"
            and ref.get("resource_version") == tool_version
        }
        if not required_ids.issubset(bound_ids):
            preserved = [
                ref
                for ref in bindings
                if ref.get("resource_type") != "tool"
                or ref.get("resource_id") not in required_ids
            ]
            await agents.update_definition(
                actor,
                identifier,
                AgentUpdate(
                    agent_name=definition["agent_name"],
                    agent_display_name=definition["agent_display_name"],
                    payload={**definition["payload"], "bindings": preserved + required},
                    owner_version=definition["owner_version"],
                ),
            )
        company = UserService(storage, policies).company_group()
        await write.users.ensure_group(company, actor=actor.user_id)
        await GrantService(write, policies).grant(
            actor,
            Grant(
                principal_type="group",
                principal_id=company.group_id,
                resource_type="agent",
                resource_id=identifier,
                resource_view_type="system",
                resource_owner_type="system",
                resource_owner_id=actor.user_id,
            ),
            write=write,
        )
