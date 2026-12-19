import strawberry
from strawberry_django.optimizer import DjangoOptimizerExtension

from apps.lists.graphql.mutations import ListMutations
from apps.lists.graphql.queries import ListQueries
from apps.subtasks.graphql.mutations import SubtaskMutations
from apps.tags.graphql.mutation import TagMutations
from apps.tags.graphql.query import TagQueries
from apps.tasks.graphql.mutations import TaskMutations
from apps.tasks.graphql.queries import TaskQueries


@strawberry.type
class Query(ListQueries, TagQueries, TaskQueries):
    pass


@strawberry.type
class Mutation(ListMutations, SubtaskMutations, TagMutations, TaskMutations):
    pass


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation,
    extensions=[DjangoOptimizerExtension]
)
