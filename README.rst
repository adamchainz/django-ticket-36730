django-ticket-36730
===================

Reproduction for `Ticket #36730 <https://code.djangoproject.com/ticket/36730>`__.

Setup:

.. code-block:: console

    $ uv run ./manage.py migrate

    $ uv run ./manage.py shell -c 'import test'
    7 objects imported automatically (use -v 2 for details).

    baby.mama_id=7, baby.dada_id=8
    Traceback (most recent call last):
      File "/...././manage.py", line 21, in <module>
        main()
        ~~~~^^
      File "/...././manage.py", line 17, in main
        execute_from_command_line(sys.argv)
        ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^
      File "/.../django/django/core/management/__init__.py", line 443, in execute_from_command_line
        utility.execute()
        ~~~~~~~~~~~~~~~^^
      File "/.../django/django/core/management/__init__.py", line 437, in execute
        self.fetch_command(subcommand).run_from_argv(self.argv)
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
      File "/.../django/django/core/management/base.py", line 416, in run_from_argv
        self.execute(*args, **cmd_options)
        ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/core/management/base.py", line 460, in execute
        output = self.handle(*args, **options)
      File "/.../django/django/core/management/commands/shell.py", line 261, in handle
        exec(options["command"], {**globals(), **self.get_namespace(**options)})
        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<string>", line 1, in <module>
      File "/..../test.py", line 12, in <module>
        print(f"{form.is_valid()=}")
                 ~~~~~~~~~~~~~^^
      File "/.../django/django/forms/forms.py", line 206, in is_valid
        return self.is_bound and not self.errors
                                     ^^^^^^^^^^^
      File "/.../django/django/forms/forms.py", line 201, in errors
        self.full_clean()
        ~~~~~~~~~~~~~~~^^
      File "/.../django/django/forms/forms.py", line 339, in full_clean
        self._post_clean()
        ~~~~~~~~~~~~~~~~^^
      File "/.../django/django/forms/models.py", line 513, in _post_clean
        self.validate_constraints()
        ~~~~~~~~~~~~~~~~~~~~~~~~~^^
      File "/.../django/django/forms/models.py", line 533, in validate_constraints
        self.instance.validate_constraints(exclude=exclude)
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/base.py", line 1653, in validate_constraints
        constraint.validate(model_class, self, exclude=exclude, using=using)
        ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/constraints.py", line 212, in validate
        if not Q(self.condition).check(against, using=using):
               ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/query_utils.py", line 180, in check
        query.add_q(Q(Coalesce(self, True, output_field=BooleanField())))
        ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/sql/query.py", line 1671, in add_q
        clause, _ = self._add_q(q_object, can_reuse)
                    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/sql/query.py", line 1703, in _add_q
        child_clause, needed_inner = self.build_filter(
                                     ~~~~~~~~~~~~~~~~~^
            child,
            ^^^^^^
        ...<7 lines>...
            update_join_types=update_join_types,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        )
        ^
      File "/.../django/django/db/models/sql/query.py", line 1542, in build_filter
        condition = filter_expr.resolve_expression(
            self, allow_joins=allow_joins, reuse=can_reuse, summarize=summarize
        )
      File "/.../django/django/db/models/expressions.py", line 301, in resolve_expression
        expr.resolve_expression(query, allow_joins, reuse, summarize, for_save)
        ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/query_utils.py", line 95, in resolve_expression
        clause, joins = query._add_q(
                        ~~~~~~~~~~~~^
            self,
            ^^^^^
        ...<4 lines>...
            summarize=summarize,
            ^^^^^^^^^^^^^^^^^^^^
        )
        ^
      File "/.../django/django/db/models/sql/query.py", line 1703, in _add_q
        child_clause, needed_inner = self.build_filter(
                                     ~~~~~~~~~~~~~~~~~^
            child,
            ^^^^^^
        ...<7 lines>...
            update_join_types=update_join_types,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        )
        ^
      File "/.../django/django/db/models/sql/query.py", line 1528, in build_filter
        return self._add_q(
               ~~~~~~~~~~~^
            filter_expr,
            ^^^^^^^^^^^^
        ...<7 lines>...
            update_join_types=update_join_types,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        )
        ^
      File "/.../django/django/db/models/sql/query.py", line 1703, in _add_q
        child_clause, needed_inner = self.build_filter(
                                     ~~~~~~~~~~~~~~~~~^
            child,
            ^^^^^^
        ...<7 lines>...
            update_join_types=update_join_types,
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        )
        ^
      File "/.../django/django/db/models/sql/query.py", line 1560, in build_filter
        value = self.resolve_lookup_value(value, can_reuse, allow_joins, summarize)
      File "/.../django/django/db/models/sql/query.py", line 1325, in resolve_lookup_value
        value = value.resolve_expression(
            self,
        ...<2 lines>...
            summarize=summarize,
        )
      File "/.../django/django/db/models/expressions.py", line 904, in resolve_expression
        return query.resolve_ref(self.name, allow_joins, reuse, summarize)
               ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/.../django/django/db/models/sql/query.py", line 2077, in resolve_ref
        join_info = self.setup_joins(
            field_list, self.get_meta(), self.get_initial_alias(), can_reuse=reuse
        )
      File "/.../django/django/db/models/sql/query.py", line 1927, in setup_joins
        path, final_field, targets, rest = self.names_to_path(
                                           ~~~~~~~~~~~~~~~~~~^
            names[:pivot],
            ^^^^^^^^^^^^^^
        ...<2 lines>...
            fail_on_missing=True,
            ^^^^^^^^^^^^^^^^^^^^^
        )
        ^
      File "/.../django/django/db/models/sql/query.py", line 1832, in names_to_path
        raise FieldError(
        ...<2 lines>...
        )
    django.core.exceptions.FieldError: Cannot resolve keyword 'dada_id' into field. Choices are: _check

But if you downgrade to Django 5.2:

.. code-block:: console

    $ uv add django~=5.2
    Resolved 6 packages in 44ms
    Uninstalled 1 package in 446ms
    Installed 1 package in 73ms
    Bytecode compiled 997 files in 280ms
     - django==6.0a1
     + django==5.2.7

…then it works:

.. code-block:: console

    $ uv run ./manage.py shell -c 'import test'
    1 object imported automatically (use -v 2 for details).

    baby.mama_id=13, baby.dada_id=14
    form.is_valid()=False
    form.errors={'dada': ['This field is required.']}
    form.cleaned_data={'mama': <Turtle: Turtle object (13)>}
