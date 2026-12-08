import strawberry

from apps.tasks.graphql.queries import TaskQueries
from apps.tasks.graphql.mutations import TaskMutations
from apps.users.graphql.queries import UserQueries
from apps.users.graphql.mutation import UserMutation

@strawberry.type
class Query(TaskQueries,UserQueries):
    pass


@strawberry.type
class Mutation(TaskMutations,UserMutation):
    pass


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
)